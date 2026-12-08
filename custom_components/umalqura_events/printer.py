"""Print appointment pages from the phone app through Home Assistant over IPP.

The Home Assistant phone apps ignore browser print requests, so the card sends
page pictures here and Home Assistant hands them to the household printer. The
printer address comes from YAML or from Home Assistant's own IPP integration;
the card never chooses where pages go.
"""
from urllib.parse import urlsplit
import struct
import zlib

JPEG = "image/jpeg"
PDF = "application/pdf"
MAX_PAGE_BYTES = 4_000_000
FORMAT_NOT_SUPPORTED = 0x040A


def printer_url(configured, entries):
    """Return the http(s) address to post IPP jobs to, or None."""
    if configured:
        return normalize(configured)
    found = []
    for entry in entries:
        data = getattr(entry, "data", {}) or {}
        host = data.get("host")
        if not host:
            continue
        scheme = "https" if data.get("ssl") else "http"
        port = data.get("port") or 631
        path = data.get("base_path") or "/ipp/print"
        found.append(f"{scheme}://{host}:{port}/{path.lstrip('/')}")
    # Several printers would be a guess; ask the owner to name one in YAML.
    return found[0] if len(found) == 1 else None


def normalize(url):
    parts = urlsplit(str(url).strip())
    scheme = {"ipp": "http", "ipps": "https", "http": "http", "https": "https"}.get(parts.scheme.lower())
    if not scheme or not parts.hostname:
        raise ValueError("Printer address must look like ipp://192.168.1.50/ipp/print")
    port = parts.port or 631
    path = parts.path or "/ipp/print"
    return f"{scheme}://{parts.hostname}:{port}{path}"


def _attr(tag, name, value):
    name_b, value_b = name.encode(), value.encode()
    return bytes([tag]) + struct.pack(">H", len(name_b)) + name_b + struct.pack(">H", len(value_b)) + value_b


def print_job_request(url, user, job_name, document_format, request_id=1):
    """Encode an IPP/1.1 Print-Job request header (the document follows it)."""
    ipp_uri = url.replace("https://", "ipps://", 1).replace("http://", "ipp://", 1)
    return (b"\x01\x01" + struct.pack(">HI", 0x0002, request_id) + b"\x01"
            + _attr(0x47, "attributes-charset", "utf-8")
            + _attr(0x48, "attributes-natural-language", "en")
            + _attr(0x45, "printer-uri", ipp_uri)
            + _attr(0x42, "requesting-user-name", (user or "Home Assistant")[:255])
            + _attr(0x42, "job-name", job_name[:255])
            + _attr(0x49, "document-format", document_format)
            + b"\x03")


def response_status(body):
    if len(body) < 8:
        raise ValueError("The printer sent an unreadable answer")
    return struct.unpack(">H", body[2:4])[0]


def jpeg_size(data):
    """Read width and height from a baseline or progressive JPEG."""
    if data[:2] != b"\xff\xd8":
        raise ValueError("Page is not a JPEG picture")
    i = 2
    while i + 9 < len(data):
        if data[i] != 0xFF:
            i += 1
            continue
        marker = data[i + 1]
        length = struct.unpack(">H", data[i + 2:i + 4])[0]
        if marker in (0xC0, 0xC1, 0xC2):
            height, width = struct.unpack(">HH", data[i + 5:i + 9])
            return width, height
        i += 2 + length
    raise ValueError("Page picture size is unreadable")


def jpeg_pdf(data):
    """Wrap one JPEG in a one-page A4 PDF for printers that refuse pictures."""
    width, height = jpeg_size(data)
    page_w, page_h = 595.28, 841.89
    scale = min(page_w / width, page_h / height)
    w, h = width * scale, height * scale
    draw = f"q {w:.2f} 0 0 {h:.2f} {(page_w - w) / 2:.2f} {page_h - h:.2f} cm /Im0 Do Q".encode()
    objects = [
        b"<< /Type /Catalog /Pages 2 0 R >>",
        b"<< /Type /Pages /Kids [3 0 R] /Count 1 >>",
        f"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 {page_w} {page_h}] /Resources << /XObject << /Im0 4 0 R >> >> /Contents 5 0 R >>".encode(),
        f"<< /Type /XObject /Subtype /Image /Width {width} /Height {height} /ColorSpace /DeviceRGB /BitsPerComponent 8 /Filter /DCTDecode /Length {len(data)} >>\nstream\n".encode() + data + b"\nendstream",
        f"<< /Length {len(draw)} >>\nstream\n".encode() + draw + b"\nendstream",
    ]
    out, offsets = bytearray(b"%PDF-1.4\n"), []
    for number, body in enumerate(objects, 1):
        offsets.append(len(out))
        out += f"{number} 0 obj\n".encode() + body + b"\nendobj\n"
    xref = len(out)
    out += f"xref\n0 {len(objects) + 1}\n0000000000 65535 f \n".encode()
    out += b"".join(f"{o:010d} 00000 n \n".encode() for o in offsets)
    out += f"trailer\n<< /Size {len(objects) + 1} /Root 1 0 R >>\nstartxref\n{xref}\n%%EOF\n".encode()
    return bytes(out)


async def send_page(post, url, user, page, number):
    """Send one page; retry as PDF when the printer refuses JPEG pictures."""
    if not page or len(page) > MAX_PAGE_BYTES:
        raise ValueError("Page picture is empty or too large")
    name = f"Appointments page {number}"
    status = response_status(await post(url, print_job_request(url, user, name, JPEG, number) + page))
    if status == FORMAT_NOT_SUPPORTED:
        status = response_status(await post(url, print_job_request(url, user, name, PDF, number) + jpeg_pdf(page)))
    if status >= 0x0100:
        raise ValueError(f"The printer refused the page (code 0x{status:04x})")

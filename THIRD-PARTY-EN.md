# Libraries bundled in the optional PDF helper

The owner states that the original project code is their own programming. The following third-party tools are bundled inside `umalqura-print-pdf.js`; they do not require a separate Home Assistant installation, account, or API key.

- **html2canvas 1.4.1** renders preview elements to images; its notice identifies MIT.
- **jsPDF 4.2.1** creates PDF pages; its bundle includes MIT notices and license text.
- **DOMPurify 3.4.17** sanitizes HTML; its notice identifies Apache-2.0 and MPL-2.0. Review the original dual-license wording when redistributing.
- **pako 2.2.0** provides compression; its notice identifies MIT and Zlib.
- **svg-pathdata** processes SVG paths; retain its source and license notice as bundled.
- Additional contributor and tool notices, including Microsoft and regenerator-runtime, are present in the library bundle.

These licenses permit use and modification under their own terms. They do not make the whole card the work of those library authors, and this summary is not a replacement for the complete licenses. Preserve copyright names and license notices when copying or modifying the helper.

The PDF helper file itself is unchanged. Its original bundled notice block is also copied to `THIRD-PARTY-NOTICES.txt` for review. This summary does not license the clock images or choose a license for the owner's code; image redistribution rights must be confirmed before public release.

Original sources: https://github.com/niklasvh/html2canvas , https://github.com/parallax/jsPDF , https://github.com/cure53/DOMPurify , https://github.com/nodeca/pako , and https://github.com/nfroidure/svg-pathdata .

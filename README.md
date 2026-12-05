# Umm al-Qura Date Card for Home Assistant — 1.1.0

<img src="docs/two-calendars-en.png" alt="Gregorian and Umm al-Qura dates with Date Converter and Appointment details tabs" width="320">

<img src="docs/two-calendars-analog-en.png" alt="Gregorian and Umm al-Qura dates with analog clock" width="320">

<img src="docs/umalqura-calendar.png" alt="Main UmmAlQura calendar" width="320">

English guide | [Arabic guide](README-AR.md)

## 1. What is included

This distribution contains **one custom dashboard card**: `umalqura-date-card`. It combines an analog or digital clock, Umm al-Qura and Gregorian calendars, private appointments, reminders, and appointment printing.

The supporting files are:

- The compressed install file `umalqura-date-card.js`. No readable card source and no separate `.min.js` file are distributed.
- Sixteen original clock-face images under `clock/`.
- The optional `umalqura-print-pdf.js` helper for saving appointment printouts as PDF.
- The `umalqura_events` companion integration for private appointments and server-side reminders.
- Example notification destinations and optional LG webOS TV reminder support.
- English and Arabic guides, publishing instructions, third-party notices, and a GitHub/HACS repository template.

The combined distribution is **1.1.0**. Both the card and appointment engine are installed together under `umalqura_events`; the existing appointment storage format and the accepted 19.7.4 card behavior are unchanged.

Back up Home Assistant before installation. Never publish your real `config`, `.storage`, `secrets.yaml`, access tokens, user IDs, network addresses, or appointments.

## 2. One HACS download installs both

This is now an **Integration**, not a Dashboard-only repository. Download **UmmAlQura Calendar — card and appointments** once in HACS; the download includes the compressed card, clocks, optional PDF helper, and the private appointment integration. It does not install a second HACS repository or require a separate card download.

The package does **not** automatically restart Home Assistant or choose your notification destinations. After downloading, complete the activation below. Catalog inclusion is still awaiting review; until accepted, use **HACS → ⋮ → Custom repositories**, add `https://github.com/mmarts/umalqura-date-card`, and choose **Integration**.

For a manual installation, copy the complete `custom_components/umalqura_events/` folder to `/config/custom_components/umalqura_events/`. HACS places the same folder automatically. Never put real appointment data, user IDs, tokens or notification YAML inside its `frontend/` folder.

## 3. Activate and add the calendar card

1. Back up Home Assistant. In HACS, download this repository as **Integration**.
2. Restart Home Assistant completely (not just a dashboard refresh).
3. Open **Settings → Devices & services → Add integration**. Search for **UmmAlQura Calendar**, select it, and confirm. This activates both the card and private appointments. If it does not appear, clear the browser cache after restarting.
4. The integration loads the bundled card automatically. **Do not add a separate dashboard resource.** Reload the dashboard after activation.
5. Edit your dashboard, select **Add card → Manual**, and paste:

```yaml
type: custom:umalqura-date-card
english_date: true
calendars: both
clock_type: analog
clock_face_image: /umalqura_static/clock/clock01.png
event_delete_after: "00:00:05"
```

6. Save. For a digital clock, set `clock_type: digital` and omit `clock_face_image`.
7. Private appointments work after activation. Configure notification destinations in section 5 if you want reminders on your devices.

### Upgrading from the two-repository installation

If this repository is already installed in HACS as **Dashboard**, remove its old HACS entry and add the same repository URL again as **Integration**. Changing the download category is required; updating the old Dashboard entry alone cannot install Python integration files.

Keep `/config/.storage/umalqura_events`, your existing `umalqura_appointmants.yaml`, destination IDs and dashboard settings. The combined package uses the same integration domain and appointment storage; it does not import or recreate appointments. Do not run updates from the older `umalqura-events` HACS repository after switching, because both install to the same folder. Remove only its HACS download/management entry **before** downloading the combined package, with a backup; do not delete appointment storage or reminder YAML. Remove the old manually-added card resource, reload the browser, and update old clock-image URLs to `/umalqura_static/clock/clockNN.png`. Legacy `umalqura_events:` YAML setup remains supported and automatically loads the bundled card after restart, so existing YAML users need not add a second instance.

## 4. Use the clock and calendars

- The Hijri conversion uses the card's authoritative Umm al-Qura table, not the phone browser's Islamic calendar. The Home Assistant card supports 1300–1600 AH.
- The compatible `umalqura()` API and the 1,741-entry `ummalqura_dat` table remain available.
- Use the month arrows to navigate. A day displays dates according to the selected calendar mode. Hovering or focusing a day shows both dates, with the card's own calendar first.
- Double-click either date box on a desktop to open the date converter. On touch devices, use the corresponding date control.
- In Gregorian-only mode, **Show dual dates** controls the separate dual-date button and is off by default. Umm al-Qura and Both modes keep their dual-date control available.
- Choose Clock01–Clock16, seconds, language, theme, and clock style from the visual card editor where available.
- The appointment-calendar icon opens your monthly appointments without losing the open month or selected day.
- Clock and appointment scheduling use Home Assistant's configured timezone.

### Date converter

Double-click either date box to open **Date Converter**. Enter a Gregorian date and select **Greg ⇒ Hijri**, or enter an Umm al-Qura date and select **Hijri ⇒ Greg**. The result shows both dates. Select the converter title to collapse or expand it; **×** closes the converter tab.

<img src="docs/converter-en.png" alt="Date converter window showing Gregorian and Umm al-Qura dates" width="320">

## 5. Install private appointments and reminder destinations

1. The appointment engine is already included and activated by section 3; **do not install it separately**.
2. For a new installation, copy `examples/umalqura_appointmants.yaml` to `/config/umalqura_appointmants.yaml`. For an upgrade, merge only the examples you need; do not replace your existing destination file or change destination IDs used by saved appointments.
3. Add or merge this in `configuration.yaml`, without duplicating an existing `umalqura_events:` key:

```yaml
umalqura_events:
  umalqura_appointmant: !include umalqura_appointmants.yaml
```

4. Replace example actions and entities with real actions from **Developer tools → Actions**. Example phone destination:

```yaml
my_phone:
  users: ["YOUR_HA_USER_ID"]
  label: "My phone"
  kind: phone_message
  service: notify.mobile_app_YOUR_PHONE
  data:
    title: "{title}"
    message: "{message}"
```

5. Assign every destination to explicit Home Assistant user IDs. Empty `users` leaves it unavailable. Each user, including an administrator, can see and edit only their own appointments. Keep destination IDs stable.
6. Run **Developer tools → YAML → Check configuration**, then restart Home Assistant completely.

The integration is activated through **Add integration**; notification destinations are configured through YAML. Restart after changing destination YAML. Destination examples are in `examples/umalqura_appointmants.yaml` in the repository; they are not installed automatically and must be assigned explicitly to your HA users.

## 6. Create appointments and reminders

### Add an appointment

Example adding window with fictional details. Choose the date, time, description and notification options, then select **Save**.

<img src="docs/add-appointment-en.png" alt="Adding an appointment" width="320">

On a desktop, double-click a day. On a phone, select the day and use **Add appointment**. Enter the description and time, select a notification destination, and set the lead time. Reminder and lead-time fields remain visible.

Recurrence options:

- **Once**: one appointment.
- **Daily**: repeats daily, with an optional **Except** weekday list.
- **Weekly**: repeats weekly.
- **Monthly**: follows the Gregorian day and uses the last valid day in shorter months.

For Daily appointments, selected **Except** days receive no notification. The appointment list shows the remaining active weekdays on the recurrence line. Selecting all seven days means a new appointment is not saved; when editing an existing appointment, use the normal delete confirmation if you want to remove it.

A lead time of `01:00` means one hour before the appointment; `00:00` means at the appointment time. The appointment and its first reminder must be in the future. **Number of notifications** is the total delivery count, and the interval controls the delay between deliveries. Later deliveries still respect appointment expiry.

**Counter** set to `0` means unlimited recurrence with an increasing counter. A positive value counts down until the record is removed. **Delete after event** controls expiry; changing that card setting applies to an existing appointment when that appointment is saved again.

Reminders run in Home Assistant while browsers are closed. `Sent` means Home Assistant accepted the action, not guaranteed device delivery. A failed destination does not block other destinations, and failed or uncertain sends are not automatically retried.

### Appointment list

Open **Appointment details** on the card to see your saved appointments. Each row shows the date, time, description, notification device, first reminder time and status. The pencil edits an appointment; the × removes it with confirmation.

These are fictional examples, not personal appointments. Daily rows list only the active weekdays.

<img src="docs/appointment-list-en.png" alt="Example appointment list" width="320">

## 7. Print appointments and save PDF

The printer icon beside the appointment list opens an in-page preview. **Print** uses the browser's print dialog; **Close** removes temporary print content.

The optional PDF helper is included alongside the bundled card at:

```text
/config/custom_components/umalqura_events/frontend/umalqura-print-pdf.js
```

Do not register the helper as another dashboard resource. The card detects it only inside the print dialog. Browser printing and IPP printing continue to work when the helper is absent; **Save as PDF** becomes available only after a valid same-origin helper is detected.

IPP printing requires the separate **IPP Print** integration with authenticated JPEG submission support, such as `github.com/wleonhardt/ha-ipp-print`. Home Assistant's ordinary printer-status IPP integration is not enough. With multiple printers, select the intended printer's **Current job** sensor using `ipp_entity`.

Private appointment text is rasterized locally into JPEG pages and submitted once per page. It is not stored under public `www`. If a job's result is uncertain, inspect the printer queue before trying again manually.

The Daily active-weekday line appears in the appointment list, browser printing, and PDF. Current appointment IPP output extracts the time and description only, so that extra recurrence line is not included there.

Some Companion App versions do not open the system print dialog. Open the same dashboard in Chrome on Android or Safari on iPhone. A working phone printer setup, such as AirPrint or an Android print service, is still required.

## 8. Optional LG webOS TV reminders

The LG support page temporarily opens the TV browser, displays the reminder, generates three fixed beeps locally, and attempts to restore the previous source or turn off a TV that was previously off. This is not an overlay on top of a TV channel.

1. Configure Home Assistant's **LG webOS TV** integration and accept pairing.
2. Keep `tv-message.html` inside the integration’s `frontend/` folder, beside the calendar card at the path shown above.
3. Merge `examples/lg-tv-message/lg_tv_message_scripts.yaml` into your existing scripts. Do not duplicate a `script:` key; if you use `script: !include scripts.yaml`, merge the entries into that included file.
4. If you also want manually typed TV messages, merge the helpers and wrapper script from `tv-message-inputs.yaml` into the appropriate existing sections. This uses built-in Home Assistant helpers and scripts, not another custom card.
5. Merge `appointment-destination.yaml` into your appointment destination file, assign explicit users, replace the example TV entity and page URL, and keep the destination ID stable.
6. For wake support, enable `wake_on_lan:` once and set the TV's active-network MAC address in the example script/destination. Network wake support varies by TV model and connection.
7. Check configuration, restart Home Assistant, and test the script from **Developer tools → Actions** before relying on a real appointment.

The reminder text travels in the URL fragment and is not written to a public message file, but it may appear in Home Assistant traces and on the TV. Do not use highly sensitive information. Physical wake, beep, browser launch, mute restoration, and source restoration depend on the TV. These files do not provide Samsung TV support.

## 9. GitHub and the HACS catalog

The combined repository is `mmarts/umalqura-date-card`, in the **Integration** category. HACS downloads `custom_components/umalqura_events` with its bundled `frontend` assets in one operation. `hacs.json` must not specify a Dashboard filename. Both HACS Integration validation and Hassfest must pass before a full release is published.

The catalog request must add only `mmarts/umalqura-date-card` to HACS's `integration` list, not the `plugin` list or a second events repository. Until accepted by HACS maintainers, users must add the combined repository under Custom repositories as Integration. Acceptance is not automatic.

The original code uses the MIT license chosen by the owner; keep third-party PDF notices and confirm clock-image redistribution rights. Preserve previous tags for existing installations and increment future combined releases without reusing a tag.

## 10. Troubleshooting and verification limits

- **Card does not appear:** confirm the combined Integration is downloaded, Home Assistant was restarted and UmmAlQura Calendar was activated. Then reload the browser. The integration registers the card automatically; do not add a manual resource. Check `/umalqura_static/umalqura-date-card.js` for a 404.
- **Clock face is missing:** verify `clock/clock01.png` through `clock16.png` are inside `custom_components/umalqura_events/frontend/clock/` and that the selected filename matches exactly.
- **No notification destinations:** check the include path, the exact `umalqura_appointmant` spelling, explicit user IDs, configuration validation, and the full restart.
- **No reminder arrives:** test the underlying `notify` or `script` action directly in Developer tools. Configure phone permissions, Alexa, Telegram, SMTP, or WhatsApp independently before using their destination examples.
- **Phone printing fails:** use Safari or Chrome instead of the Companion App. IPP and PDF have their own requirements described above.
- **LG does not display or restore:** inspect the script trace and test your model's webOS support. Restarting Home Assistant or stopping the script during its delay can interrupt cleanup.

The combined activation and authenticated appointment save/readback were checked on a real local Home Assistant 2025.6.3 instance at desktop and phone widths. Calendar and reminder regression tests also passed. Physical phones, TV, printer, remote access and HACS catalog acceptance remain device- or reviewer-dependent.

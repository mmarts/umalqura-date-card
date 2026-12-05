# Umm al-Qura Date Card for Home Assistant — 1.0.1

<img src="docs/two-calendars-en.png" alt="Gregorian and Umm al-Qura dates with Date Converter and Appointment details tabs" width="320">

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

The calendar distribution starts at **1.0.1**. The companion integration keeps its independent version **1.13.0** so existing appointment storage remains compatible. The upstream calendar baseline is 19.7.4; the accepted calendar behavior is unchanged.

Back up Home Assistant before installation. Never publish your real `config`, `.storage`, `secrets.yaml`, access tokens, user IDs, network addresses, or appointments.

## 2. Installation layout

Extract the ZIP. Copy the **contents** of `home-assistant/www/` into `/config/www/`, and the **contents** of `home-assistant/custom_components/` into `/config/custom_components/` if you use appointments.

`/config/www` corresponds to `/local` in browser URLs. Do not place notification examples or credentials inside `www`, because that directory is web-accessible.

```text
/config/www/community/umalqura-date-card/
  umalqura-date-card.js
  umalqura-print-pdf.js
  tv-message.html
  clock/clock01.png ... clock16.png

/config/custom_components/umalqura_events/
  __init__.py
  model.py
  manifest.json
```

Use Home Assistant's File Editor or Studio Code Server, or another config-share method already available on your installation. On Docker, `/config` means Home Assistant's configuration folder, not a system folder on the computer.

## 3. Install the calendar card

1. Copy `home-assistant/www/community/umalqura-date-card/` to `/config/www/community/umalqura-date-card/`, including the complete `clock` folder.
2. Open **Settings → Dashboards → Resources**. Depending on your Home Assistant version, this may instead be under the dashboard's edit menu. Enable Advanced Mode if your version requires it.
3. Add one **JavaScript Module** resource:

```yaml
url: /local/community/umalqura-date-card/umalqura-date-card.js?v=1.0.1
type: module
```

4. Edit your dashboard, choose **Add card → Manual**, and paste:

```yaml
type: custom:umalqura-date-card
english_date: false
calendars: both
clock_type: analog
clock_face_image: /local/community/umalqura-date-card/clock/clock01.png
event_delete_after: "00:00:05"
```

5. Save and reload the dashboard. If you see `Custom element doesn't exist: umalqura-date-card`, verify the resource URL and file path, then clear the browser or Companion App frontend cache.
6. For a digital clock, set `clock_type: digital` and omit `clock_face_image`.

The clock and calendars work without the companion integration. Appointments and reminders require the integration described below.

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

1. Copy `home-assistant/custom_components/umalqura_events/` to `/config/custom_components/umalqura_events/`.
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

This integration is configured through YAML; do not look for an **Add integration** dialog.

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

The optional PDF helper must be at:

```text
/config/www/community/umalqura-date-card/umalqura-print-pdf.js
```

Do not register the helper as another dashboard resource. The card detects it only inside the print dialog. Browser printing and IPP printing continue to work when the helper is absent; **Save as PDF** becomes available only after a valid same-origin helper is detected.

IPP printing requires the separate **IPP Print** integration with authenticated JPEG submission support, such as `github.com/wleonhardt/ha-ipp-print`. Home Assistant's ordinary printer-status IPP integration is not enough. With multiple printers, select the intended printer's **Current job** sensor using `ipp_entity`.

Private appointment text is rasterized locally into JPEG pages and submitted once per page. It is not stored under public `www`. If a job's result is uncertain, inspect the printer queue before trying again manually.

The Daily active-weekday line appears in the appointment list, browser printing, and PDF. Current appointment IPP output extracts the time and description only, so that extra recurrence line is not included there.

Some Companion App versions do not open the system print dialog. Open the same dashboard in Chrome on Android or Safari on iPhone. A working phone printer setup, such as AirPrint or an Android print service, is still required.

## 8. Optional LG webOS TV reminders

The LG support page temporarily opens the TV browser, displays the reminder, generates three fixed beeps locally, and attempts to restore the previous source or turn off a TV that was previously off. This is not an overlay on top of a TV channel.

1. Configure Home Assistant's **LG webOS TV** integration and accept pairing.
2. Keep `tv-message.html` beside the calendar card at the path shown above.
3. Merge `examples/lg-tv-message/lg_tv_message_scripts.yaml` into your existing scripts. Do not duplicate a `script:` key; if you use `script: !include scripts.yaml`, merge the entries into that included file.
4. If you also want manually typed TV messages, merge the helpers and wrapper script from `tv-message-inputs.yaml` into the appropriate existing sections. This uses built-in Home Assistant helpers and scripts, not another custom card.
5. Merge `appointment-destination.yaml` into your appointment destination file, assign explicit users, replace the example TV entity and page URL, and keep the destination ID stable.
6. For wake support, enable `wake_on_lan:` once and set the TV's active-network MAC address in the example script/destination. Network wake support varies by TV model and connection.
7. Check configuration, restart Home Assistant, and test the script from **Developer tools → Actions** before relying on a real appointment.

The reminder text travels in the URL fragment and is not written to a public message file, but it may appear in Home Assistant traces and on the TV. Do not use highly sensitive information. Physical wake, beep, browser launch, mute restoration, and source restoration depend on the TV. These files do not provide Samsung TV support.

## 9. Publish on GitHub and HACS

GitHub stores the project and GitHub Releases distributes ZIP files. GitHub Marketplace is not a Home Assistant dashboard-card store; use HACS for card discovery and installation.

The package contains one repository template: `github/umalqura-date-card/`. Upload the **contents of that folder**, not its parent `github` folder, into a repository named `umalqura-date-card`.

1. Confirm redistribution rights for the clock images and bundled PDF libraries. The owner states that the original project code is their own programming. No open-source license has been selected on their behalf; read `RIGHTS-NOTICE.md` and retain third-party notices.
2. Create a GitHub repository. Keep it Private until image/library rights are resolved; make it Public only when you are permitted to publish everything.
3. Upload `README.md`, `hacs.json`, `dist/`, `docs/`, `RIGHTS-NOTICE.md`, and `.github/workflows/validate.yml`. Add a suitable LICENSE only for code/content you are entitled to license.
4. Add a real screenshot of the calendar card without personal appointments or names. Add a description, Topics such as `home-assistant`, `hacs`, and `lovelace`, and enable Issues.
5. Commit the files. Open **Releases → Draft a new release**, create tag `v1.0.1`, attach the distribution ZIP and guides, and publish the release.
6. In HACS, open **Custom repositories**, add the repository as **Dashboard**, download it, and test the resource, clock faces, appointments, and printing.
7. Open the repository's **Actions** tab and confirm the HACS validation workflow passes without ignores.
8. To request inclusion in the public HACS store, follow `hacs.xyz/docs/publish/include/`: fork `hacs/default`, add `OWNER/umalqura-date-card` alphabetically to the `plugin` file, and open a complete pull request. Acceptance is not guaranteed.

HACS Dashboard installation does not automatically install the Python companion integration or YAML reminder destinations. Install those manually. Publishing the integration separately requires an Integration repository, completed manifest metadata, Hassfest validation, and its own release.

For later public releases, increment the version and the manual resource `?v=` value. Do not rename an already published release or reuse its tag.

## 10. Troubleshooting and verification limits

- **Card does not appear:** verify the JavaScript Module URL, check that the file opens without a 404, and clear the frontend cache. Register only `umalqura-date-card.js`; there is no second readable or `.min.js` resource to add.
- **Clock face is missing:** verify `clock/clock01.png` through `clock16.png` are inside `community/umalqura-date-card/clock/` and that the selected filename matches exactly.
- **No notification destinations:** check the include path, the exact `umalqura_appointmant` spelling, explicit user IDs, configuration validation, and the full restart.
- **No reminder arrives:** test the underlying `notify` or `script` action directly in Developer tools. Configure phone permissions, Alexa, Telegram, SMTP, or WhatsApp independently before using their destination examples.
- **Phone printing fails:** use Safari or Chrome instead of the Companion App. IPP and PDF have their own requirements described above.
- **LG does not display or restore:** inspect the script trace and test your model's webOS support. Restarting Home Assistant or stopping the script during its delay can interrupt cleanup.

This package has been checked with simulated Home Assistant responses. Your physical Home Assistant installation, phones, TV, printer, external access, GitHub release, and HACS acceptance still require testing on your own accounts and devices.

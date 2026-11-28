# My Church 6.0.0 — iPhone / iOS Project

**Visible app name:** My Church  
**Bundle ID:** `com.infinitymen2.mychurch`  
**Developer:** ENG. Mark Eshak — Infinity MEN2

## Preserved original interface
This project contains the enhanced HTML based on your original React Artifact. It keeps the original black-and-gold visual system, embedded React production bundle, church logo, original 11 departments, the added management areas, and the original form/table flow.

## First screen and access
The activation screen has been removed from the displayed startup flow. The first screen is the original-style login screen with quick-fill choices for **Admin** and **User**. The User role can add/edit records but cannot delete them; the Admin role controls deletion and backup/reset functions in the interface.

Local starter credentials (testing only):
- Admin: `admin` / `admin`
- User: `user` / `user`

**Security limitation:** these credentials are embedded in client-side JavaScript and are not secure authentication. Anyone with access to the HTML can inspect or bypass them. Do not use them to protect confidential personal, child, pastoral, or financial records. Production use requires a server-side backend, real authentication, role enforcement, and encrypted backups.

## Included areas
- Original: Finance, meetings, Sunday School, maintenance, aid, servants, warehouse, donations, canteen, bus, trips.
- Added: Members, families, attendance, events, tasks, rooms/bookings, documents/archive.
- System areas: Reports Center, System Settings, Developer Information.
- Reports: CSV export and print-to-PDF through the browser print dialog.
- Settings: church name, 9 languages, local JSON backup/restore, admin-only local reset.
- Developer information: ENG. Mark Eshak, Software Engineer, Infinity MEN2, Linktree and portfolio.

## Languages
Arabic, English, Spanish, French, German, Italian, Portuguese, Turkish, and Russian. User-entered record content is not automatically translated.

## Data storage
Records are stored in this browser/device using local storage. There is no multi-device cloud synchronization. Use **Settings → Backup** and keep secure copies. Do not store sensitive records until server security is implemented.

## Preview on Windows
1. Extract this ZIP.
2. Open PowerShell in the extracted project folder.
3. Run `py -m http.server 8080`.
4. Open `http://localhost:8080` in Chrome or Edge.

## Web build
Requires Node.js 22 or later (CI uses Node 24).

```bash
npm install
npm run build:web
```

## iPhone / iOS native build
This ZIP includes the platform-specific GitHub Actions workflow under `.github/workflows/`. **Keep the hidden `.github` folder when uploading.**

### Unsigned simulator build
1. Upload the extracted project to GitHub, including `.github`.
2. Run **Build My Church iOS Simulator App** in Actions.
3. Download `my-church-ios-simulator`. It is for the iOS Simulator, not direct installation on a physical iPhone.

### Signed IPA build
Run **Build Signed My Church IPA** only after configuring Apple Developer signing. Add these GitHub repository secrets:
- `IOS_CERTIFICATE_P12_BASE64`
- `IOS_CERTIFICATE_PASSWORD`
- `IOS_PROVISIONING_PROFILE_BASE64`
- `APPLE_TEAM_ID`

A real-device IPA requires a valid Apple Distribution certificate and matching provisioning profile.

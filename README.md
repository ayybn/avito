# Avito AZ — Android starter

A multilingual local marketplace prototype for Azerbaijan.

## Languages
- Russian
- Azerbaijani
- Turkish
- English

## Current prototype features
- Marketplace home screen
- Search by listing title and city
- Category filters
- Favorites
- Create a listing locally
- Language switcher
- AZN currency display

## Build an APK
The GitHub Actions workflow builds a debug APK when files are pushed to the \`main\` branch, or when manually started:

1. Open the repository's **Actions** tab.
2. Select **Build Avito AZ APK**.
3. Tap **Run workflow**.
4. Wait for the workflow to finish.
5. Download the \`avito-az-debug-apk\` artifact ZIP from the completed run and extract the APK.

## Important
This is an early UI prototype. Listings and favorites are stored only in app memory and reset when the app closes. Accounts, server database, image uploads, chat, moderation, and real publishing are not connected yet.

The project uses its own starter UI and branding. It is not affiliated with or endorsed by Avito.

=== privacy
# Kati Privacy Policy

**Effective date:** {DATE}
**App:** Kati AI Photo Editor (Android, package `com.kati.photo`)
**Provider:** Nakarin Kachatan (Lingora Lab), Thailand ("we", "us")
**Contact:** {EMAIL}

Kati is a photo editor. Most features work entirely on your phone. This policy explains what leaves your phone, why, and how you can delete it.

## 1. Summary
- **On-device editing:** edits, beauty tools, face looks, body shape, background removal, ID photos, filters and collages run on your phone. These photos are **not sent to our server**.
- **AI profile photo:** only when you use **AI profile photo** is the one photo you pick sent to our server and to our AI provider (OpenAI, or fal as a backup when OpenAI is unavailable or busy) to create the result. It is deleted after processing.
- **No account:** we do not ask for your name, email or phone number. The app uses an anonymous ID created on install.
- **Payments:** Google Play handles all payments. We never see your card details.
- **Usage statistics:** anonymous counts of which tools are used, to improve the app. You can turn this off in Settings.
- **Crash reports:** if the app crashes, a technical report with no photos or personal details helps us fix it. It follows the same switch as usage statistics.
- **Delete anytime:** in **Me → Settings → Delete my data**.

## 2. Photo access and permissions
- Kati uses the Android photo picker. The app sees **only the photos you choose**, not your whole gallery.
- **Camera:** used only when you open the camera inside Kati.
- **Saving:** saved photos go to `Pictures/Kati`, and ID-photo PDFs go to `Documents/Kati`.
- Kati does not ask for permission to read all your photos or files.
- **Android backup:** in the current version (0.1.0), photos kept inside the app (the small "before" copies, photos taken with Kati's camera and cut-out masks) may be included in Android's own backup to **your own Google Drive**, if backup is on for your phone. They do not go to our server. The next version will exclude them. You can turn backup off in your phone's settings.

## 3. Data we process
### 3.1 Photos used for AI profile photo
- **What we send:** the single photo you select for an AI profile photo style.
- **Where it goes:** our server on Google Cloud in Bangkok, Thailand, and then OpenAI (our main AI image provider) to create the result. When OpenAI is unavailable or busy, the same photo goes to fal (fal.ai, our backup provider, which runs the FLUX image model) instead.
- **How long we keep it:** we delete the photo and the result from our server right after processing. We do not use your photos to train models. OpenAI processes the image under its API data policy and may keep API data for a limited time for abuse monitoring before deleting it. When fal is used, we ask fal not to store the request and to delete the result file within 10 minutes; fal processes the image under its [privacy policy](https://fal.ai/privacy) and may keep limited service logs.
- **Reporting a result:** if you tap "Report this result", we receive only the style, the reason you chose and the request number. Never the photo.
- **Legal basis (EEA/UK):** performing the service you asked for.

### 3.2 Anonymous app ID and AI photos
- We use Firebase Anonymous Authentication to create a random ID for your installation.
- Our server stores this ID with your remaining AI photos and your AI profile photo history list (style names and dates, not photos).
- This lets your AI photos work across app restarts. It is not linked to your name or Google account.

### 3.3 Purchases (Kati Premium)
- Google Play processes purchases.
- To give you Premium AI photos, our server receives the purchase token and product ID from the app and checks them with Google Play.
- We store the subscription status, plan and renewal date with your anonymous ID.
- We do not receive your payment details.
- **AI photo packs:** one-time purchases through Google Play (not a subscription, no automatic renewal). Our server receives the purchase token and product ID, checks them with Google Play and adds the photos to your anonymous ID. Pack photos do not expire. So that you can restore packs after deleting the app or changing phones, our server also stores the Google Play order number of each pack with your anonymous ID.

### 3.4 App integrity and settings
- **App integrity:** we use Firebase App Check to confirm that requests come from the genuine app. This helps prevent abuse of AI photos.
- **Remote settings:** we use Firebase Remote Config to switch features on or off. This downloads settings to your phone. It does not upload your personal data.
- **Server logs:** when the app contacts our server, the log records the IP address, the time and technical details of the request. Logs are kept for no more than 30 days, then deleted automatically. They never contain photos.

### 3.5 Abuse-prevention records
- To prevent misuse of AI profile photo and repeated abuse of pack restores or refunds, our server keeps a minimal counter linked to your anonymous ID and device-integrity checks.
- This counter is kept even after you use "Delete my data". Without it, someone could reset the app again and again to get around these limits.
- The counter contains no photos and no personal details.

### 3.6 Usage statistics (Firebase Analytics)
- **What we collect:** anonymous events such as opening the app, opening or applying a tool (its name only), saving (the number of tools used), opening the Premium page or the pack sheet (from which screen) and a completed purchase.
- **Purchases:** for a completed purchase, Google Analytics automatically records the product ID, product name, price, currency and quantity, and whether it is a subscription, a free trial or an introductory price. It does not receive your card or payment details.
- **Never collected:** your photos, text you type, file names or GPS location. No advertising ID, no Google Signals and no user ID linked to you.
- **Approximate location:** we do not collect GPS location. Google Analytics estimates your approximate country and city from your IP address. Turning off the statistics switch below stops this.
- **Why:** to learn which tools people use and where the app can be improved. Legal basis (EEA/UK): your consent. Elsewhere: our legitimate interest in improving the app.
- **EEA, UK and Switzerland:** nothing is collected unless you agree in Google's consent form.
- **Turn it off:** **Me → Settings → Send anonymous usage statistics**. Sending stops at once. "Delete my data" also resets the statistics ID.
- **Kept:** 2 months in Google Analytics, then deleted.

### 3.7 Crash reports (Firebase Crashlytics)
- **What we collect:** when the app crashes or a tool fails: the phone model, Android version, app version, where in the app's code the problem happened, and only these details: the tool that was open, the photo's size in pixels (for example 4000×3000), the phone's total memory and whether the GPU or CPU was used. Crashlytics also adds a random installation ID that is not linked to your name or account.
- **Never collected:** your photos, text you type, file names, file paths or your location. No user ID.
- **Why:** to find and fix crashes. Legal basis (EEA/UK): your consent. Elsewhere: our legitimate interest in an app that works.
- **Same switch as usage statistics:** turning off **Send anonymous usage statistics** also stops crash reports and deletes reports not yet sent. In the EEA, UK and Switzerland nothing is sent unless you agree in Google's consent form.
- **Kept:** 90 days in Firebase Crashlytics, then deleted.

## 4. What we do not do
- We do not sell your personal data.
- We do not upload your gallery or any photo you did not choose for AI profile photo.
- We do not use your photos to train AI models.
- We do not use facial data to identify you. Face points used by the beauty tools are calculated on your phone and are not stored or sent.
- We do not use advertising IDs, and Kati shows no ads.

## 5. Sharing
- **Service providers** who help run the app: Google (Firebase, Cloud Run, Google Play), OpenAI (AI profile photo image creation) and fal (backup AI image creation, when OpenAI is unavailable or busy).
- **Crash reports** are processed for us by Google (Firebase Crashlytics).
- **Legal reasons:** we may share data if the law requires it.
- **Sharing you choose:** when you share a photo or a before/after clip to another app, such as TikTok, Instagram, Facebook or X, that app's own privacy policy applies.

## 6. International transfers
- Our server is in Thailand. Google, OpenAI and fal may process data in other countries, including the United States.
- Where required, these transfers are protected by the providers' standard contractual clauses.

## 7. Retention
| Data | How long we keep it |
|---|---|
| Photo you choose for AI profile photo, and the result | Deleted right after processing on our server |
| AI profile photo history list | Until you delete it or use "Delete my data" |
| Premium AI photos and subscription status | Kept until you ask us to delete it; there is no automatic deletion yet. Premium AI photos come back when you restore your purchase |
| AI photo packs: remaining photos and Google Play order numbers | Kept so you can restore them, until you ask us to delete them; there is no automatic deletion yet |
| Result reports (style, reason, request number) | Kept until you ask us to delete it; there is no automatic deletion yet |
| Abuse-prevention counter | Kept until you ask us to delete it; there is no automatic deletion yet |
| Server logs (with IP address) | No more than 30 days, then deleted automatically |
| Usage statistics | 2 months (Google Analytics), then deleted |
| Crash reports | 90 days (Firebase Crashlytics), then deleted |
| Data on your phone | Until you delete it or uninstall the app |

## 8. Your choices and rights
- **Delete:** in the app, go to **Me → Settings → Delete my data**. This removes favourites, settings and AI profile photo history on your phone and on our server, and resets the usage-statistics ID. Your saved photos, Premium subscription, remaining AI photos and pack order numbers are kept. See [How to delete your data](delete.html).
- **Usage statistics:** turn them off in **Me → Settings → Send anonymous usage statistics**.
- **Crash reports:** the same switch turns them off. "Delete my data" also deletes crash reports not yet sent.
- **Uninstall:** uninstalling removes all app data on your phone.
- **Your rights:** depending on where you live (for example GDPR in the EEA/UK, PDPA in Thailand, Indonesia or Malaysia, LGPD in Brazil or Vietnam's PDPD), you may have the right to access, correct, delete, object to or restrict processing of your data, and to complain to your data-protection authority.
- To use these rights, email {EMAIL} with the subject "Kati privacy".

## 9. Children
- Kati is not directed to children under 13, or under the minimum age in your country.
- We do not knowingly collect data from children. If you believe a child has used AI profile photo, contact us and we will delete the related data.

## 10. Security
- **In transit:** data is encrypted with HTTPS.
- **On the server:** access is limited, and keys are kept in Google Secret Manager.
- No method is 100% secure, but we keep the data we hold to a minimum.

## 11. Changes
If we change this policy, we will update the effective date and, for important changes, tell you in the app.

## 12. Contact
Nakarin Kachatan (Lingora Lab) · Thailand · {EMAIL}

=== terms
# Kati Terms of Use

**Effective date:** {DATE}
**Provider:** Nakarin Kachatan (Lingora Lab), Thailand ("we", "us")
**Contact:** {EMAIL}

By downloading or using Kati ("the app"), you agree to these Terms. If you do not agree, please do not use the app. Our [Privacy Policy](privacy.html) explains how we handle data.

## 1. Who can use Kati
- You must be at least 13 years old, or the minimum age in your country, to use Kati.
- If you are under 18, you need permission from a parent or guardian to buy Kati Premium.

## 2. Your photos
- **You keep ownership.** You own the photos you edit and the results you create.
- **What we may do with them:** we use your photos only to provide the features you ask for. Most editing happens on your phone.
- **AI profile photo:** when you use AI profile photo, you give us and our AI providers a limited permission to process the photo you choose, only to create your result. We delete it afterwards, as described in the Privacy Policy.
- **Your responsibility:** you must have the right to use every photo you edit. This includes having the consent of the people in it.

## 3. Acceptable use
You agree not to use Kati to:
- edit or share photos of other people in a way that harasses, humiliates or deceives them, or without their permission when consent is required;
- create sexual content involving anyone under 18, or any sexual content of a real person without their consent;
- impersonate someone, create fake identity documents or commit fraud. ID-photo tools are only for making your own genuine photos for official applications;
- break any law or infringe anyone's copyright, trademark or privacy;
- reverse-engineer, copy or resell the app, abuse AI photos, or try to get around purchases or security checks.

We may suspend AI features for an installation that breaks these rules. You can report an AI result with "Report this result".

## 4. Edited images and AI results
- Beauty, face-shape, body-shape and AI tools change how people look. Results are creative edits, not a true picture of reality. Please be thoughtful about how you share them.
- AI results are created automatically and may contain mistakes. We do not guarantee any particular result.
- **ID photos:** we follow published size rules, but each authority decides what it accepts. Please check the current requirements of the office you are applying to. We are not responsible if a photo is rejected.

## 5. Kati Premium and AI photos
- **Subscriptions:** Kati Premium is sold through Google Play as an auto-renewing subscription (weekly, monthly or yearly). The price is shown in the app and on Google Play before you buy.
- **Billing:** Google Play charges your account when you confirm the purchase and at the start of each renewal period, unless you cancel at least 24 hours before the period ends.
- **Cancelling:** you can cancel anytime in Google Play → Payments & subscriptions. You keep Premium until the end of the paid period.
- **Refunds:** refunds are handled under Google Play's refund policy. We cannot issue refunds directly.
- **Free trials:** if a free trial is offered, it turns into a paid subscription when it ends unless you cancel before then.
- **AI photos and free trials:** a free trial does not include AI photos. They start with the first paid period.
- **AI photos:** Premium gives AI photos for each billing period (monthly or weekly) as shown in the app. Unused Premium AI photos do not carry over to the next period. AI photos have no cash value and cannot be transferred to anyone else or sold. Premium AI photos come back on a new installation when you restore your purchase.
- **AI photo packs:** packs are one-time purchases through Google Play, not subscriptions, and they do not renew. Google Play shows the price before you buy. Pack photos do not expire, have no cash value and cannot be transferred to anyone else. If you delete the app or change phones, you can restore your remaining pack photos with the Google Play order number in **Me → Settings → Restore AI photo packs**. Member-price packs are for Premium members only: if one is bought without Premium, it gives no photos and is refunded through Google Play. A pending payment gives the photos once Google Play confirms it.
- **Changes:** we may change Premium features or prices in the future. Price changes will follow Google Play's rules for telling subscribers.

## 6. Free version
- The free version may add a small Kati logo to saved photos.
- Some tools let you try Premium features before saving. Saving them requires Premium.

## 7. Our app
- Kati, its design, logo and mascot (Mochi) belong to us.
- We give you a personal, non-exclusive, non-transferable licence to use the app for your own non-commercial purposes, plus commercial use of your own edited photos, such as product photos for your shop.
- Kati includes open-source components under their own licences, listed in Settings → Open-source licences.

## 8. Third-party services
- Kati uses services from Google (Google Play, Firebase), OpenAI and fal.
- When you share to apps such as TikTok, Instagram, Facebook or X, their terms apply. We are not responsible for those services.

## 9. Disclaimers
Kati is provided "as is" and "as available". To the extent the law allows, we make no warranties that the app will be error-free, always available or suitable for a particular purpose.

## 10. Limitation of liability
- To the extent the law allows, we are not liable for indirect or consequential losses, or for loss of data or photos. Please keep backups of photos that matter to you.
- Our total liability to you is limited to the amount you paid for Kati Premium and AI photo packs in the 12 months before the claim.
- Nothing in these Terms limits rights you have under consumer-protection laws that cannot be waived.

## 11. Ending use
- You can stop using Kati at any time by uninstalling it. Remember to also cancel any subscription in Google Play.
- We may stop offering the app or some features. If we stop a paid feature, we will try to give reasonable notice.

## 12. Changes to these Terms
- We may update these Terms. We will change the effective date and, for important changes, tell you in the app.
- If you keep using Kati after changes take effect, you accept the new Terms.

## 13. Governing law
- These Terms are governed by the laws of Thailand.
- If you are a consumer living in another country, you keep the protections of your local law.

## 14. Contact
Nakarin Kachatan (Lingora Lab) · Thailand · {EMAIL}

=== delete
# How to delete your Kati data

**App:** Kati AI Photo Editor (package `com.kati.photo`) · **Provider:** Nakarin Kachatan (Lingora Lab)

## Delete in the app
1. Open Kati and tap **Me** at the bottom.
2. Tap **Settings** (the gear).
3. Scroll down and tap **Delete my data**.
4. Read the list and tap **Delete data**. You need an internet connection.

## What is deleted
- Favourites (filters, looks, recipes) and all settings on your phone.
- Your AI profile photo history, on your phone and on our server.
- The anonymous usage-statistics ID (a new one is made).
- Crash reports on your phone that have not been sent yet.

## What is kept
- Photos you saved to your phone (delete them in your gallery).
- Your Premium subscription (manage or cancel it in Google Play → Payments & subscriptions).
- Your remaining AI photos, your AI photo packs and their Google Play order numbers (so you can restore them), and a minimal abuse-prevention counter with no photos or personal details (kept until you ask us to delete it; there is no automatic deletion yet).
- Server logs with your IP address (deleted automatically within 30 days).
- In the current version (0.1.0), a copy of photos kept inside the app that Android may have backed up to your own Google Drive. You can delete it in your Google Drive backup settings.

Photos used for AI profile photo are never kept: they are deleted from our server right after the picture is made.

## Without the app
If you no longer have the app, email **{EMAIL}** with the subject "Kati delete my data". We reply within 30 days. Uninstalling the app removes all app data on your phone.

[Privacy Policy](privacy.html) · [Terms of Use](terms.html)

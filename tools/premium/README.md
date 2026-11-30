# Al Gazal premium design method (approved 30 Nov 2026 after team feedback)

Fonts (Adobe Fonts kit dem3gse): El Messiri Bold (headlines, brand) + IBM Plex Arabic Medium/SemiBold (body, numbers).
Colors: navy #0A1A30, gold #C9A24A / #D9B45E, cream #F3E9D2. Thin gold frame inset 30px, gold divider lines.

Pipeline (Express cannot fetch GitHub images, and the sandbox cannot download Express PNGs directly):
1. gen2.py  -> HTML with TEXT ONLY, each page twice: black bg (.k) and white bg (.w). Send to Adobe export_html_to_express
   (Typekit link https://use.typekit.net/dem3gse.css).
2. download_design (image/png) -> asset_inline_preview each page with size=1350/1920, jpegQuality=100 (saved to tool-results).
3. comp.py  -> difference matting: alpha = 1 - (white-black)/255 ; color = black/alpha  -> transparent text layers (mat/*.png).
4. build.py -> composite: photo bg + navy gradients + gold frame/lines (PIL) + text layer; reel = zoompan per scene + xfade + music.
Post 1080x1350, story 1080x1920, reel 1080x1920. No prices, blur plates/faces/flags.

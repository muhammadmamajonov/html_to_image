from html2image import Html2Image

hti = Html2Image()
hti.screenshot(
    html_file='index.html',  # HTML faylingiz
    css_file='style.css',   # CSS faylingiz
    save_as='output.png'    # Natija fayl nomi
)

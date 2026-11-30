from zipfile import ZipFile

with ZipFile('../TEMP/fruits.zip','w') as zip_out:
    zip_out.write('../DATA/apple.png')
    zip_out.write('../DATA/banana.jpg')
    zip_out.write('../DATA/cherry.jpg')

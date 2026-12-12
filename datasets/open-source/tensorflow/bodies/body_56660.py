from l3.Runtime import _l_
image_path = os.path.join(PREFIX_PATH, "png", "testdata", "lena_gray.png")
_l_(22161)
image_data = convert_image_to_csv.get_image(23, 19, False, image_path)
_l_(22162)
self.assertEqual((19, 23, 3), image_data.shape)
_l_(22163)


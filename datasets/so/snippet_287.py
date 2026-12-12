from l3.Runtime import _l_
try:
    import glob
    _l_(2093)

except ImportError:
    pass
try:
    import os
    _l_(2095)

except ImportError:
    pass

#to get the current working directory name
cwd = os.getcwd()
_l_(2096)
#Load the images from images folder.
for f in glob.glob('images\*.jpg'):
    _l_(2100)

    dir_name = get_dir_name(f)
    _l_(2097)
    image_file_name = dir_name + '.jpg'
    _l_(2098)
    #To print the file name with path (path will be in string)
    print (image_file_name)
    _l_(2099)

os.listdir(directory)
_l_(2101)


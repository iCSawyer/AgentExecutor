from l3.Runtime import _l_
try:
    import xml.dom.minidom
    _l_(2214)

except ImportError:
    pass

file = open("./content.xml", 'r')
_l_(2215)
xml_string = file.read()
_l_(2216)
file.close()
_l_(2217)

parsed_xml = xml.dom.minidom.parseString(xml_string)
_l_(2218)
pretty_xml_as_string = parsed_xml.toprettyxml()
_l_(2219)

file = open("./content_new.xml", 'w')
_l_(2220)
file.write(pretty_xml_as_string)
_l_(2221)
file.close()
_l_(2222)


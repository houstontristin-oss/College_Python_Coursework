
"""
m = {'Student': ['Porcupine, Egbert', 'Pickle, Edwina', 'Quux, Winton', 'Garply, Mephista'],
     'NetId': ['eporcupi', 'epickle', 'wquux', 'mgarply'],
     'Major': ['CS', 'BIOL', 'ARTS', 'ENSC'],
     'Courses': ['CS1210, CS1080, MATH2055, ANTH1100', 'BIOL1450, BIOL1070, MATH2248, CHEM1150',
                 'ARTS2100, ARTS2750, CS1210, ARTH1990', 'ENSC2300,GEOG1170, FS2020, STAT2870']}
print(m['Student'])
"""

"""
This the case above, change each student to have their information
as nested dictionaries
"""


ROUTES = {
       'Burlington': ['St Albans', 'Montpelier', 'Middlebury'],
       'Montpelier': ['Burlington', 'White River Junction',
                      'St Johnsbury'],
       'White River Junction': ['Montpelier', 'Brattleboro',
                                'St Johnsbury'],
       'Brattleboro': ['White River Junction'],
       'Newport': ['St Johnsbury'],
       'St Albans': ['Burlington', 'Swanton'],
       'St Johnsbury': ['Montpelier', 'Newport',
                        'White River Junction'],
       'Swanton': ['St Albans'],
       'Middlebury': ['Burlington', 'Rutland'],
       'Rutland': ['Middlebury', 'Bennington'],
       'Bennington': ['Rutland']
}

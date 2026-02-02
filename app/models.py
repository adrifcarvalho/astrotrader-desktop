class Aspects:
    planet: str
    planet_degree: float
    degree_diff: float
    aspect: str
    type_planet: str
    type_degree: str
    valid_aspect: bool

    def __init__(self, planet, degree, aspect, typePlanet, typeDegree) -> None:
        self.planet = planet    
        self.degree_diff = degree
        self.aspect = aspect
        self.type_planet = typePlanet
        self.type_degree = typeDegree
        self.valid_aspect = False

class Planets:
    planet: str
    degree: float
    relative_degree: float
    retrograde: bool
    type: str
    qtdAspects: int
    aspectAfterTranspessoal: bool

    def __init__(self, planet, degree, relative_degree, retrograde, type) -> None:
        self.planet = planet
        self.degree = degree
        self.relative_degree = relative_degree
        self.retrograde = retrograde
        self.type = type
        self.qtdAspects = 0
        self.aspectAfterTranspessoal = False
        
class RelevantAspects:
    planet1: str
    planet2: str
    aspect: str
    aspect_degrees: int
    orbit: float
    type: str

    def __init__(self, planet1, planet2, aspect, aspect_degrees, orbit, type) -> None:
        self.planet1 = planet1
        self.planet2 = planet2
        self.aspect = aspect
        self.aspect_degrees = aspect_degrees
        self.orbit = orbit
        self.type = type

class Signs:
    SIGN = [
        {'nome': 'Áries', 'indice': 1, 'grau': 0},
        {'nome':'Touro', 'indice': 2, 'grau': 30},
        {'nome':'Gêmeos', 'indice': 3, 'grau': 60},
        {'nome':'Câncer', 'indice': 4, 'grau': 90},
        {'nome':'Leão', 'indice': 5, 'grau': 120},
        {'nome':'Virgem', 'indice': 6, 'grau': 150},
        {'nome':'Libra', 'indice': 7, 'grau': 180},
        {'nome':'Escorpião', 'indice': 8, 'grau': 210},
        {'nome':'Sagitário', 'indice': 9, 'grau': 240},
        {'nome':'Capricórnio', 'indice': 10, 'grau': 270},
        {'nome':'Aquário', 'indice': 11, 'grau': 300},
        {'nome':'Peixes', 'indice': 12, 'grau': 330}
    ]
class Decans:
    DECAN = [
        {'sign': 'aries', 'sign_num': 0, 'first_decan': 'mars', 'second_decan': 'sun', 'third_decan': 'venus'},
        {'sign': 'taurus', 'sign_num': 1, 'first_decan': 'mercury', 'second_decan': 'moon', 'third_decan': 'saturn'},
        {'sign': 'gemini', 'sign_num': 2, 'first_decan': 'jupiter', 'second_decan': 'mars', 'third_decan': 'sun'},
        {'sign': 'cancer', 'sign_num': 3, 'first_decan': 'venus', 'second_decan': 'mercury', 'third_decan': 'moon'},
        {'sign': 'leo', 'sign_num': 4, 'first_decan': 'saturn', 'second_decan': 'jupiter', 'third_decan': 'mars'},
        {'sign': 'virgo', 'sign_num': 5, 'first_decan': 'sun', 'second_decan': 'venus', 'third_decan': 'mercury'},
        {'sign': 'libra', 'sign_num': 6, 'first_decan': 'moon', 'second_decan': 'saturn', 'third_decan': 'jupiter'},
        {'sign': 'scorpio', 'sign_num': 7, 'first_decan': 'mars', 'second_decan': 'sun', 'third_decan': 'venus'},
        {'sign': 'sagittarius', 'sign_num': 8, 'first_decan': 'mercury', 'second_decan': 'moon', 'third_decan': 'saturn'},
        {'sign': 'capricorn', 'sign_num': 9, 'first_decan': 'jupiter', 'second_decan': 'mars', 'third_decan': 'sun'},
        {'sign': 'aquarius', 'sign_num': 10, 'first_decan': 'venus', 'second_decan': 'mercury', 'third_decan': 'moon'},
        {'sign': 'pisces', 'sign_num': 11, 'first_decan': 'saturn', 'second_decan': 'jupiter', 'third_decan': 'mars'}
]

class Regency:
    REGENCY = [
        {'sign': 'aries', 'sign_num': 0, 'modern': 'mars', 'tradicional': 'mars'},
        {'sign': 'taurus', 'sign_num': 1, 'modern': 'venus', 'tradicional': 'venus'},
        {'sign': 'gemini', 'sign_num': 2, 'modern': 'mercury', 'tradicional': 'mercury'},
        {'sign': 'cancer', 'sign_num': 3, 'modern': 'moon', 'tradicional': 'moon'},
        {'sign': 'leo', 'sign_num': 4, 'modern': 'sun', 'tradicional': 'sun'},
        {'sign': 'virgo', 'sign_num': 5, 'modern': 'mercury', 'tradicional': 'mercury'},
        {'sign': 'libra', 'sign_num': 6, 'modern': 'venus', 'tradicional': 'venus'},
        {'sign': 'scorpio', 'sign_num': 7, 'modern': 'pluto', 'tradicional': 'mars'},
        {'sign': 'sagittarius', 'sign_num': 8, 'modern': 'jupiter', 'tradicional': 'jupiter'},
        {'sign': 'capricorn', 'sign_num': 9, 'modern': 'saturn', 'tradicional': 'saturn'},
        {'sign': 'aquarius', 'sign_num': 10, 'modern': 'uranus', 'tradicional': 'saturn'},
        {'sign': 'pisces', 'sign_num': 11, 'modern': 'neptune', 'tradicional': 'jupiter'}
    ]

class EgyptTerms:
    EGYPT_TERM = [
        {'sign': 'aries', 'sign_num': 0, 
         'terms': [{'max_degree': 5.999999, 'planet': 'jupiter'}, {'max_degree': 11.999999, 'planet': 'venus'},
                   {'max_degree': 19.999999, 'planet': 'mercury'}, {'max_degree': 24.999999, 'planet': 'mars'}, 
                   {'max_degree': 29.999999, 'planet': 'saturn'}] },
        {'sign': 'taurus', 'sign_num': 1, 
         'terms': [{'max_degree': 7.999999, 'planet': 'venus'}, {'max_degree': 13.999999, 'planet': 'mercury'},
                   {'max_degree': 21.999999, 'planet': 'jupiter'}, {'max_degree': 26.999999, 'planet': 'saturn'},
                   {'max_degree': 29.999999, 'planet': 'mars'}] },
        {'sign': 'gemini', 'sign_num': 2, 
         'terms': [{'max_degree': 5.999999, 'planet': 'mercury'}, {'max_degree': 11.999999, 'planet': 'jupiter'},
                   {'max_degree': 16.999999, 'planet': 'venus'}, {'max_degree': 23.999999, 'planet': 'mars'},
                   {'max_degree': 29.999999, 'planet': 'saturn'}] },
        {'sign': 'cancer', 'sign_num': 3, 
         'terms': [{'max_degree': 6.999999, 'planet': 'mars'}, {'max_degree': 12.999999, 'planet': 'venus'},
                   {'max_degree': 18.999999, 'planet': 'mercury'}, {'max_degree': 25.999999, 'planet': 'jupiter'},
                   {'max_degree': 29.999999, 'planet': 'saturn'}] },
        {'sign': 'leo', 'sign_num': 4, 
         'terms': [{'max_degree': 5.999999, 'planet': 'jupiter'}, {'max_degree': 10.999999, 'planet': 'venus'},
                   {'max_degree': 17.999999, 'planet': 'saturn'}, {'max_degree': 23.999999, 'planet': 'mercury'}, 
                   {'max_degree': 29.999999, 'planet': 'mars'}] },
        {'sign': 'virgo', 'sign_num': 5, 
         'terms': [{'max_degree': 6.999999, 'planet': 'mercury'}, {'max_degree': 16.999999, 'planet': 'venus'},
                   {'max_degree': 20.999999, 'planet': 'jupiter'}, {'max_degree': 27.999999, 'planet': 'mars'},
                   {'max_degree': 29.999999, 'planet': 'saturn'}] },
        {'sign': 'libra', 'sign_num': 6, 
         'terms': [{'max_degree': 5.999999, 'planet': 'saturn'}, {'max_degree': 13.999999, 'planet': 'mercury'},
                   {'max_degree': 20.999999, 'planet': 'jupiter'}, {'max_degree': 27.999999, 'planet': 'venus'},
                   {'max_degree': 29.999999, 'planet': 'mars'}] },
        {'sign': 'scorpio', 'sign_num': 7, 
         'terms': [{'max_degree': 6.999999, 'planet': 'mars'}, {'max_degree': 10.999999, 'planet': 'venus'},
                   {'max_degree': 18.999999, 'planet': 'mercury'}, {'max_degree': 23.999999, 'planet': 'jupiter'},
                   {'max_degree': 29.999999, 'planet': 'saturn'}] },
        {'sign': 'sagittarius', 'sign_num': 8, 
         'terms': [{'max_degree': 11.999999, 'planet': 'jupiter'}, {'max_degree': 16.999999, 'planet': 'venus'},
                   {'max_degree': 20.999999, 'planet': 'mercury'}, {'max_degree': 25.999999, 'planet': 'saturn'}, 
                   {'max_degree': 29.999999, 'planet': 'mars'}] },
        {'sign': 'capricorn', 'sign_num': 9, 
         'terms': [{'max_degree': 6.999999, 'planet': 'mercury'}, {'max_degree': 13.999999, 'planet': 'jupiter'},
                   {'max_degree': 20.999999, 'planet': 'venus'}, {'max_degree': 25.999999, 'planet': 'saturn'},
                   {'max_degree': 29.999999, 'planet': 'mars'}] },
        {'sign': 'aquarius', 'sign_num': 10, 
         'terms': [{'max_degree': 6.999999, 'planet': 'mercury'}, {'max_degree': 12.999999, 'planet': 'venus'},
                   {'max_degree': 19.999999, 'planet': 'jupiter'}, {'max_degree': 24.999999, 'planet': 'mars'},
                   {'max_degree': 29.999999, 'planet': 'saturn'}] },
        {'sign': 'pisces', 'sign_num': 11, 
         'terms': [{'max_degree': 11.999999, 'planet': 'venus'}, {'max_degree': 15.999999, 'planet': 'jupiter'},
                   {'max_degree': 18.999999, 'planet': 'mercury'}, {'max_degree': 27.999999, 'planet': 'mars'},
                   {'max_degree': 29.999999, 'planet': 'saturn'}] }
    ]

class AstrologicalSubjects:
    #name: str #fortune, ASC, MC, Lua
    abs_pos: float
    degree: int
    minute: int
    second: int
    sign: str
    sign_num: int
    pointsM: int
    pointsV: int
    orbe: int
    

    def __init__(self) -> None:
        self.abs_pos = 0
        self.degree = 0
        self.sign = ''
        self.sign_num = 0
        self.aspects = []
        self.aspects_result = []

class AstrologicalAngles:
    name: str #ASC, DSC
    abs_pos: float
    degree: int
    minute: int
    second: int
    sign: str
    sign_num: int
    decan: str
    modern_regency: str
    tradicional_regency: str
    egypt_term: str

    def __init__(self, name, sign_num, abs_pos) -> None:
        self.name = name
        self.sign_num = sign_num      
        self.abs_pos = abs_pos  

        # Initialize everything
        self._get_decan()
        self._get_regency()
        self._convert_DecimalDegree_to_MinSec_Format()        
        self._get_egypt_term()

    def _get_decan(self) -> None:
        listDecans = Decans.DECAN

        for count in listDecans:
            if (count['sign_num'] == self.sign_num):                
                pos = self.abs_pos - (int(int(self.abs_pos)/30) * 30)
                if (pos < 10):
                    self.decan = count['first_decan']
                elif (pos < 20):
                    self.decan = count['second_decan']
                else:
                    self.decan = count['third_decan']
                break
	
    def _get_regency(self) -> None:
        listRegency = Regency.REGENCY

        for count in listRegency:
            if (count['sign_num'] == self.sign_num):
                self.modern_regency = count['modern']
                self.tradicional_regency = count['tradicional']
                self.sign = count['sign']
                break

    def _get_egypt_term(self) -> None:
        listTerms = EgyptTerms.EGYPT_TERM

        for count in listTerms:
            if (count['sign_num'] == self.sign_num):
                listDegrees = count['terms']

                for indice in listDegrees:
                    if (self.degree <= indice['max_degree']):
                        self.egypt_term = indice['planet']
                        break
                
                break

    def _convert_DecimalDegree_to_MinSec_Format(self) -> None:
        listSigns = Signs.SIGN

        #este grau precisa subtrair os graus anteriores da roda dos signos    
        degree = int(self.abs_pos)
        qtdSignosAnteriores = int(degree / 30)

        #após pegar a parte inteira, usar como indice na lista de signos
        totDegrees = listSigns[qtdSignosAnteriores]['grau']
        finalDegree = degree - totDegrees

        #minuto
        fMinute = (self.abs_pos - degree) * 60
        minute = int(fMinute)

        #segundo
        second = (fMinute - minute) * 60
        second = int(round(second))
        
        self.degree = finalDegree
        self.minute = minute
        self.second = second

        #arredondar se necessário
        if (second > 30):
            second = 0
            minute = minute + 1

            if minute > 59:
                minute = 0
                degree = degree = 1
                finalDegree = finalDegree + 1  
                degree = degree + 1          

            self.degree = finalDegree
            self.minute = minute
            self.second = second

            #neste caso, recalcular o grau decimal
            minute = minute / 60
            second = second / 3600
            self.abs_pos = degree + minute + second
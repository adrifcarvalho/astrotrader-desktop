#modules for timezone
import models
from datetime import datetime

#cálculos astrológicos
from kerykeion import AstrologicalSubjectFactory, KerykeionChartSVG
from kerykeion.chart_data_factory import ChartDataFactory
from kerykeion.charts.chart_drawer import ChartDrawer

#################################### FUNCTIONS FOR DATES #########################################
def return_date_UTC(strDate):
    date_str = strDate
    date_format = '%Y-%m-%d %H:%M:%S'
    date_UTC = datetime.strptime(date_str, date_format)

    return date_UTC

#################################### FUNCTIONS CHART MAPS #########################################
def create_astrological_data(iOption, date_UTC, sLat, sLong, sTimezone, sCity, sCountry):
    #create Chart Map and Chart data

    # 1. Create the Chart Map
    ceuGol = AstrologicalSubjectFactory.from_birth_data("Partida Futebol", date_UTC.year, date_UTC.month, date_UTC.day, date_UTC.hour, date_UTC.minute, 
                                     city=sCity, nation=sCountry, lng=float(sLong), lat=float(sLat), 
                                     tz_str=sTimezone, online=False, geonames_username="adrifcarvalho")
    # 2. Pre-compute chart data
    chart_data = ChartDataFactory.create_natal_chart_data(ceuGol)
    
    # 3. Create a ChartDrawer instance to generate the SVG 
    chart_figure = ChartDrawer(chart_data=chart_data, chart_language="PT")

    match iOption:
        case 1:
            return ceuGol, chart_data, chart_figure
        case 2:
            return chart_figure

############################     FUNCTIONS FOR FORMAT AND DEGRESS      ############################
def roundDegrees(abs_pos):
    degree = int(abs_pos)

    #minuto
    fMinute = (abs_pos - degree) * 60
    minute = int(fMinute)

    #segundo
    second = (fMinute - minute) * 60
    second = int(round(second))

    #arredondar se necessário
    if (second > 30):
        second = 0
        minute = minute + 1

        if minute > 59:
            minute = 0
            degree = degree + 1

        #neste caso, recalcular o grau decimal
        abs_pos = convert_DegreeMinSec_to_Decimal_Format(degree, minute, second)
           
    return abs_pos

def convert_DecimalDegree_to_MinSec(fgrau_decimal, type):
    abs_pos = fgrau_decimal
    listSigns = models.Signs.SIGN

    #se o valor absoluto for maior que 360, subtrair 360
    if (abs_pos > 360):
        abs_pos = abs_pos - 360
        
    if (abs_pos < 0):
        abs_pos = 360 - abs(abs_pos)

    #este grau precisa subtrair os graus anteriores da roda dos signos    
    degree = int(abs_pos)
    qtd_signos_anteriores = int(degree / 30)

    #após pegar a parte inteira, usar como indice na lista de signos
    tot_degrees = listSigns[qtd_signos_anteriores]['grau']
    final_degree = degree - tot_degrees

    #minuto
    fMinute = (abs_pos - degree) * 60
    minute = int(fMinute)

    #segundo
    second = (fMinute - minute) * 60
    second = int(round(second))

    #arredondar se necessário
    if (second > 30):
        second = 0
        minute = minute + 1

        if minute > 59:
            minute = 0
            degree = degree + 1
            final_degree = final_degree + 1

        #neste caso, recalcular o grau decimal
        abs_pos = convert_DegreeMinSec_to_Decimal_Format(degree, minute, second)
           
    text_degree = str(final_degree) +'º'+ str(minute) +'\''+ str(second) +'"'

    match type:
        case 1:
            return abs_pos, final_degree, minute, second, listSigns[qtd_signos_anteriores]['nome']
        case 2:
            return degree, minute, second
        case 3:
            return text_degree


def convert_DegreeMinSec_to_Decimal_Format(degree, minute, second):
    minute = minute / 60
    second = second / 3600
    abs_pos = degree + minute + second

    return abs_pos

def fiveMinutesSeparative(abs_pos):    
    #acha o grau, minuto e segundo separados
    degree, minute, second = convert_DecimalDegree_to_MinSec(abs_pos, 2)

    #aceitar 5 minutos separativos - menos 0º 5' 00"
    minute = minute - 5
    if (minute < 0):
        #subtrai um grau
        minute = 60 - abs(minute)
        degree = degree - 1

        if (degree < 0):
            degree = 360 - abs(degree)

    #agora transforma de volta em grau decimal
    min_degree = convert_DegreeMinSec_to_Decimal_Format(degree, minute, second)

    #esta é usada para pegar os 5 minutos separativos, então retorna o grau absoluto nos 360º
    return min_degree

###################################################################################################

##############################        FUNCTIONS FOR PLANETS        ################################
def orderedPlanets(ceuGol):
    list_planets = []
    
    #ordenar conforme a posicao absoluta, começar pelo sol e ir ordenando   
    list_planets.append(models.Planets('sun', roundDegrees(ceuGol.sun.abs_pos), roundDegrees(ceuGol.sun.position), ceuGol.sun.retrograde, 'P'))

    #testar todos os planetas e ordenar conforme o grau
    #lua
    bInsert = False
    for ind in range(len(list_planets)):
        if (ceuGol.moon.abs_pos < list_planets[ind].degree):
            list_planets.insert(ind, models.Planets('moon', roundDegrees(ceuGol.moon.abs_pos), roundDegrees(ceuGol.moon.position), ceuGol.moon.retrograde, 'P'))
            bInsert = True
            break
    
    if not bInsert:
        list_planets.append(models.Planets('moon', roundDegrees(ceuGol.moon.abs_pos), roundDegrees(ceuGol.moon.position), ceuGol.moon.retrograde, 'P'))

    #mercúrio
    bInsert = False
    for ind in range(len(list_planets)):
        if (ceuGol.mercury.abs_pos < list_planets[ind].degree):
            list_planets.insert(ind, models.Planets('mercury', roundDegrees(ceuGol.mercury.abs_pos), roundDegrees(ceuGol.mercury.position), ceuGol.mercury.retrograde, 'P'))
            bInsert = True
            break
    
    if not bInsert:
        list_planets.append(models.Planets('mercury', roundDegrees(ceuGol.mercury.abs_pos), roundDegrees(ceuGol.mercury.position), ceuGol.mercury.retrograde, 'P'))

    #vênus
    bInsert = False
    for ind in range(len(list_planets)):
        if (ceuGol.venus.abs_pos < list_planets[ind].degree):
            list_planets.insert(ind, models.Planets('venus', roundDegrees(ceuGol.venus.abs_pos), roundDegrees(ceuGol.venus.position), ceuGol.venus.retrograde, 'P'))
            bInsert = True
            break
    
    if not bInsert:
        list_planets.append(models.Planets('venus', roundDegrees(ceuGol.venus.abs_pos), roundDegrees(ceuGol.venus.position), ceuGol.venus.retrograde, 'P'))

    #marte
    bInsert = False
    for ind in range(len(list_planets)):
        if (ceuGol.mars.abs_pos < list_planets[ind].degree):
            list_planets.insert(ind, models.Planets('mars', roundDegrees(ceuGol.mars.abs_pos), roundDegrees(ceuGol.mars.position), ceuGol.mars.retrograde, 'P'))
            bInsert = True
            break
    
    if not bInsert:
        list_planets.append(models.Planets('mars', roundDegrees(ceuGol.mars.abs_pos), roundDegrees(ceuGol.mars.position), ceuGol.mars.retrograde, 'P'))

    #jupiter
    bInsert = False
    for ind in range(len(list_planets)):
        if (ceuGol.jupiter.abs_pos < list_planets[ind].degree):
            list_planets.insert(ind, models.Planets('jupiter', roundDegrees(ceuGol.jupiter.abs_pos), roundDegrees(ceuGol.jupiter.position), ceuGol.jupiter.retrograde, 'P'))
            bInsert = True
            break
    
    if not bInsert:
        list_planets.append(models.Planets('jupiter', roundDegrees(ceuGol.jupiter.abs_pos), roundDegrees(ceuGol.jupiter.position), ceuGol.jupiter.retrograde, 'P'))

    #saturno
    bInsert = False
    for ind in range(len(list_planets)):
        if (ceuGol.saturn.abs_pos < list_planets[ind].degree):
            list_planets.insert(ind, models.Planets('saturn', roundDegrees(ceuGol.saturn.abs_pos), roundDegrees(ceuGol.saturn.position), ceuGol.saturn.retrograde, 'P'))
            bInsert = True
            break
    
    if not bInsert:
        list_planets.append(models.Planets('saturn', roundDegrees(ceuGol.saturn.abs_pos), roundDegrees(ceuGol.saturn.position), ceuGol.saturn.retrograde, 'P'))

    #urano
    bInsert = False
    for ind in range(len(list_planets)):
        if (ceuGol.uranus.abs_pos < list_planets[ind].degree):
            list_planets.insert(ind, models.Planets('uranus', roundDegrees(ceuGol.uranus.abs_pos), roundDegrees(ceuGol.uranus.position), ceuGol.uranus.retrograde, 'T'))
            bInsert = True
            break
    
    if not bInsert:
        list_planets.append(models.Planets('uranus', roundDegrees(ceuGol.uranus.abs_pos), roundDegrees(ceuGol.uranus.position), ceuGol.uranus.retrograde, 'T'))

    #netuno
    bInsert = False
    for ind in range(len(list_planets)):
        if (ceuGol.neptune.abs_pos < list_planets[ind].degree):
            list_planets.insert(ind, models.Planets('neptune', roundDegrees(ceuGol.neptune.abs_pos), roundDegrees(ceuGol.neptune.position), ceuGol.neptune.retrograde, 'T'))
            bInsert = True
            break
    
    if not bInsert:
        list_planets.append(models.Planets('neptune', roundDegrees(ceuGol.neptune.abs_pos), roundDegrees(ceuGol.neptune.position), ceuGol.neptune.retrograde, 'T'))

    #plutão
    bInsert = False
    for ind in range(len(list_planets)):
        if (ceuGol.pluto.abs_pos < list_planets[ind].degree):
            list_planets.insert(ind, models.Planets('pluto', roundDegrees(ceuGol.pluto.abs_pos), roundDegrees(ceuGol.pluto.position), ceuGol.pluto.retrograde, 'T'))
            bInsert = True
            break
    
    if not bInsert:
        list_planets.append(models.Planets('pluto', roundDegrees(ceuGol.pluto.abs_pos), roundDegrees(ceuGol.pluto.position), ceuGol.pluto.retrograde, 'T'))

    return list_planets  

###################################################################################################

##############################        FUNCTIONS FOR ASPECTS        ################################
def findAspects(abs_pos, list_planets, sLua):
    list_aspects = []

    #ordenar os aspectos conforme o grau
    len_array = 0
    bInsert = False
    bAspect = False

    #olha planeta a planeta se faz aspecto com o elemento - Fortuna, ASC, MC e Lua    
    for ind in range(len(list_planets)):
        type_degree = 'A'

        # lua não será testada com lua
        if not(sLua == 'moon' and list_planets[ind].planet == 'moon'):                
            # para cada planeta, testa todas as alternativas de aspecto
            # se achar um, não vai para o próximo, não é possível fazer mais de um
            # aspecto com o mesmo elemento
    
            bAspect, type_aspect, fdegree_diff, type_degree = aspectExist(abs_pos, list_planets[ind].degree, sLua)  

            if (bAspect): #achou o aspecto
                if (len_array == 0): #nenhum registro ainda
                    list_aspects.append(models.Aspects(list_planets[ind].planet, fdegree_diff, type_aspect, list_planets[ind].type, type_degree))
                else:
                    #ordenar conforme ordem crescente de diferença de graus
                    for pos in range(len(list_aspects)):
                        if (fdegree_diff < list_aspects[pos].degree_diff):
                            list_aspects.insert(pos, models.Aspects(list_planets[ind].planet, fdegree_diff, type_aspect, list_planets[ind].type, type_degree))
                            bInsert = True
                            break
            
                    if not bInsert:
                        list_aspects.append(models.Aspects(list_planets[ind].planet, fdegree_diff, type_aspect, list_planets[ind].type, type_degree))

                len_array = len_array + 1

    return list_aspects

def aspectExist(abs_pos, degree_planet, sLua):
    # conjunção
    degree_aspect = 0
    type_aspect = 'C'
    type_degree = 'A'    

    bAspect, degree_diff, type_degree = compareDegreesAspects(abs_pos, degree_planet, sLua, degree_aspect)

    if not(bAspect):
        # sêxtil
        degree_aspect = 60
        type_aspect = 'S'
        bAspect, degree_diff, type_degree = compareDegreesAspects(abs_pos, degree_planet, sLua, degree_aspect)

        if not(bAspect):
            # quadratura
            degree_aspect = 90
            type_aspect = 'Q'
            bAspect, degree_diff, type_degree = compareDegreesAspects(abs_pos, degree_planet, sLua, degree_aspect)

            if not(bAspect):
                # trígono
                degree_aspect = 120
                type_aspect = 'T'
                bAspect, degree_diff, type_degree = compareDegreesAspects(abs_pos, degree_planet, sLua, degree_aspect)

                if not(bAspect):
                    # oposição
                    degree_aspect = 180
                    type_aspect = 'O'
                    bAspect, degree_diff, type_degree = compareDegreesAspects(abs_pos, degree_planet, sLua, degree_aspect)

    return bAspect, type_aspect, degree_diff, type_degree

def compareDegreesAspects(abs_pos, degree_planet, sLua, aspect_degree):
    bAspect = False
    degree_diff = 0
    type_degree = 'A'

    #encontra o grau do aspecto
    degree_aspect = abs_pos + aspect_degree

    # se passar de 360, sai de peixes e vai para áries, por exemplo
    # fortuna a 20º de peixes = 350º. O Sêxtil será em 20º de Touro - 350 + 60 = 410. 
    # Para transformar em 20º de Touro --> 410 - 360 = 50º = 20 de Touro
    if (degree_aspect >= 360):
        degree_aspect = degree_aspect - 360

    #se estiver nos primeiros graus de áries, nem compensa o cálculo no momento    
    if (degree_aspect < 0.083333):
        degree_aspect = 0.083333

    # aceitar 5 minutos separativos 0º 5' 00"
    #min_degree = fiveMinutesSeparative(degree_aspect)
    min_degree = degree_aspect

    # dar uma margem de no máximo 2 graus a menos que o próximo aspecto
    if (aspect_degree == 60) or (aspect_degree == 90):
        max_degree = degree_aspect + 28
    else:
        max_degree = degree_aspect + 58

    if (degree_planet >= min_degree) and (degree_planet <= max_degree):
        #encontra a diferenca de graus
        degree_diff = degree_planet - degree_aspect
        bAspect = True

        if (degree_diff < 0):
            type_degree = 'S'
            degree_diff = abs(degree_diff)
    else:
        # se o grau mínimo ficar negativo, o aspecto exato está nos primeiros graus de áries 
        # e é preciso checar se tem algum planeta fazendo aspecto nos últimos graus de peixes
        # isso só acontece se estiver no grau zero de Áries com os primeiros 4 minutos
        if (min_degree < 0):
            min_degree360 = 360 - abs(min_degree)
            max_degree360 = 360

            if (degree_planet >= min_degree360) and (degree_planet <= max_degree360):
                #encontra a diferenca de graus
                degree_diff = degree_planet - abs_pos                
                bAspect = True

                if (degree_diff < 0):
                    type_degree = 'S'
                    degree_diff = abs(degree_diff)
        else:
            # se o grau máximo passar de 360, o aspecto exato está nos últimos graus de peixes,
            # e é preciso checar se tem algum planeta fazendo aspecto nos primeiros graus de áries
            # como testamos até 59 graus para conjunção, pode virar se o aspecto estiver de 
            # aquário em diante
            if (max_degree > 360):
                min_degree360 = 0
                max_degree360 = max_degree - 360

                if (degree_planet >= min_degree360) and (degree_planet <= max_degree360):
                    #encontra a diferenca de graus
                    #degree_diff = degree_planet - abs_pos
                    #neste caso, a diferença é a soma do grau do aspecto até dar 360, mais os graus do planeta
                    degree_diff = (360 - degree_aspect) + degree_planet
                    bAspect = True
    
                    if (degree_diff < 0):
                        type_degree = 'S'
                        degree_diff = abs(degree_diff)


    # procurar no sentido anti-horário
    if not(bAspect):
        #somente para sêxtil, quadratura e trígono
        if (aspect_degree == 60) or (aspect_degree == 90) or (aspect_degree == 120):
            degree_aspect = abs_pos - aspect_degree
            if (degree_aspect < 0):
                degree_aspect = 360 - abs(degree_aspect)
    
            #aceitar 5 minutos separativos 0º 5' 00"

            #MELHORAR SAPORRA DEPOIS!!!
            #se estiver nos primeiros graus de áries, nem compensa o cálculo no momento    
            if (degree_aspect < 0.08333333):
                degree_aspect = 0.08333333

            #min_degree = fiveMinutesSeparative(degree_aspect)
            min_degree = degree_aspect

            # dar uma margem de no máximo 2 graus a menos que o próximo aspecto
            if (aspect_degree == 60) or (aspect_degree == 90):
                max_degree = degree_aspect + 28
            else:
                max_degree = degree_aspect + 58

            if (degree_planet >= min_degree) and (degree_planet <= max_degree):
                #encontra a diferenca de graus
                degree_diff = degree_planet - degree_aspect
                bAspect = True

                if (degree_diff < 0):
                    type_degree = 'S'
                    degree_diff = abs(degree_diff)
            else:
                if (min_degree < 0):
                    min_degree360 = 360 - abs(min_degree)
                    max_degree360 = 360

                    if (degree_planet >= min_degree360) and (degree_planet <= max_degree360):
                        #encontra a diferenca de graus
                        degree_diff = degree_planet - abs_pos
                        bAspect = True

                        if (degree_diff < 0):
                            type_degree = 'S'
                            degree_diff = abs(degree_diff)
                else:
                    if (max_degree > 360):
                        #parte dos graus em peixes e parte em áries
                        min_degree360 = 0
                        max_degree360 = max_degree - 360

                        if (degree_planet >= min_degree360) and (degree_planet <= max_degree360):
                            #encontra a diferenca de graus
                            #neste caso, a diferença é a soma do grau do aspecto até dar 360, mais os graus do planeta
                            degree_diff = (360 - degree_aspect) + degree_planet
                            bAspect = True
                      
                            if (degree_diff < 0):
                                type_degree = 'S'
                                degree_diff = abs(degree_diff)

    return bAspect, degree_diff, type_degree

def find_aspect_less_1degree(allAspects, planets):
    # Função para analisar todos os aspectos entre os planetas e salvar numa lista 
    # somente aqueles que tiverem diferença de grau menos que um grau
    list_aspects = []
    # apenas os aspectos necessários
    relevant_aspects = ['conjunction', 'sextile', 'square', 'trine', 'opposition']
    # velocidade de cada planeta em relação à órbita da Terra, do mais para o menos veloz
    velocityPlanets = ['moon','sun','mercury','venus','mars','jupiter','saturn','uranus','neptune','pluto']

    for aspect in allAspects:
        if (abs(aspect['orbit']) <= 1.083333):
            #verifica se é um aspecto válido
            if (aspect['aspect'].lower() in relevant_aspects):
                #verifica se ambos os elementos envolvidos são planetas válidos
                p1 = False
                p2 = False
                p1_degree = 0
                p2_degree = 0

                for ind in range(len(planets)):
                    if (planets[ind].planet == aspect['p1_name'].lower()):
                        p1 = True
                        p1_degree = planets[ind].relative_degree
                    else:
                        if (planets[ind].planet == aspect['p2_name'].lower()):
                            p2 = True
                            p2_degree = planets[ind].relative_degree

                #agora verifica se ambos os elementos são planetas válidos
                if (p1 and p2):
                    # verifica qual é o planeta mais rápido - se o planeta 02 for o mais rápico, por exemplo, Sol primeiro e Lua depois, é preciso trocar,
                    # colocar Lua na frente, para funcionar o restante da lógica construída
                    ind_planet1 = 0
                    ind_planet2 = 0

                    for ind in range(len(velocityPlanets)):
                        if (aspect['p1_name'].lower() == velocityPlanets[ind]):
                            ind_planet1 = ind

                        if (aspect['p2_name'].lower() == velocityPlanets[ind]):
                            ind_planet2 = ind

                    if (ind_planet1 < ind_planet2): #significa que o primeiro planeta é o mais veloz
                        #verifica se é um aspecto separativo ou não
                        if (p1_degree < p2_degree): #aspecto aproximativo                        
                            #adiciona na lista de planetas válidos
                            list_aspects.append(models.RelevantAspects(aspect['p1_name'].lower(), aspect['p2_name'].lower(), aspect['aspect'].lower(), 
                                                                      aspect['aspect_degrees'], abs(aspect['orbit']), 'A'))
                        else:
                            list_aspects.append(models.RelevantAspects(aspect['p1_name'].lower(), aspect['p2_name'].lower(), aspect['aspect'].lower(), 
                                                                      aspect['aspect_degrees'], abs(aspect['orbit']), 'S'))
                    else: #significa que está trocado, o planeta 02 que é o mais veloz
                        if (p2_degree < p1_degree): #aspecto aproximativo                        
                            #adiciona na lista de planetas válidos
                            list_aspects.append(models.RelevantAspects(aspect['p2_name'].lower(), aspect['p1_name'].lower(), aspect['aspect'].lower(), 
                                                                      aspect['aspect_degrees'], abs(aspect['orbit']), 'A'))
                        else:
                            list_aspects.append(models.RelevantAspects(aspect['p2_name'].lower(), aspect['p1_name'].lower(), aspect['aspect'].lower(), 
                                                                      aspect['aspect_degrees'], abs(aspect['orbit']), 'S'))

    return list_aspects

###################################################################################################

############################        FUNCTIONS FOR COMPUTE POINTS       ############################
def analizePoints(fortune, ascendente, meioceu, lua, fifth_house, angleASC, angleDSC, angleMC, angleFC, angle5th, angle11th, calc_type_planet):
    points_mandante = 0
    points_visitante = 0
    menor_orbe = 0
    #points_mandante_v2 = 0
    #points_visitante_v2 = 0

    # verificar os aspectos de cada um dos 4 elementos, aqui representados 
    # por uma lista de aspectos de cada elemento, do menor para o maior

    #primeira somatória, o primeiro aspecto com planeta pessoal
    
    #fortuna
    fortune.pointsM, fortune.pointsV, fortune.aspects_result, fortune.orbe = addPoints('Fortuna', fortune.aspects, angleASC, angleDSC, angleMC, angleFC, angle5th, angle11th, calc_type_planet)
    #points_mandante = points_mandante + fortune.pointsM
    #points_visitante = points_visitante + fortune.pointsV
    #points_mandante_v2 = points_mandante_v2 + fortune.pointsM
    #points_visitante_v2 = points_visitante_v2 + fortune.pointsV

    #ascendente
    ascendente.pointsM, ascendente.pointsV, ascendente.aspects_result, ascendente.orbe = addPoints('Ascendente', ascendente.aspects, angleASC, angleDSC, angleMC, angleFC, angle5th, angle11th, calc_type_planet)
    #points_mandante = points_mandante + ascendente.pointsM
    #points_visitante = points_visitante + ascendente.pointsV
 
    #meio céu
    meioceu.pointsM, meioceu.pointsV, meioceu.aspects_result, meioceu.orbe = addPoints('Meio Céu', meioceu.aspects, angleASC, angleDSC, angleMC, angleFC, angle5th, angle11th, calc_type_planet)
    #points_mandante = points_mandante + meioceu.pointsM
    #points_visitante = points_visitante + meioceu.pointsV
    #points_mandante_v2 = points_mandante_v2 + meioceu.pointsM
    #points_visitante_v2 = points_visitante_v2 + meioceu.pointsV
 
    #Lua
    lua.pointsM, lua.pointsV, lua.aspects_result, lua.orbe = addPoints('Lua', lua.aspects, angleASC, angleDSC, angleMC, angleFC, angle5th, angle11th, calc_type_planet)
    #points_mandante = points_mandante + lua.pointsM
    #points_visitante = points_visitante + lua.pointsV

    #fifth_house
    fifth_house.pointsM, fifth_house.pointsV, fifth_house.aspects_result, fifth_house.orbe = addPoints('5ª Casa', fifth_house.aspects, angleASC, angleDSC, angleMC, angleFC, angle5th, angle11th, calc_type_planet)
    #points_mandante = points_mandante + fifth_house.pointsM
    #points_visitante = points_visitante + fifth_house.pointsV
    #points_mandante_v2 = points_mandante_v2 + fifth_house.pointsM
    #points_visitante_v2 = points_visitante_v2 + fifth_house.pointsV

    # VERSÃO NOVA
    # Comparar o orbe de cada elemento e usar o menor orbe como resultado

    if (fortune.orbe < ascendente.orbe):
        orbe = fortune.orbe
        element_name = 'FORTUNA'
        points_mandante = fortune.pointsM
        points_visitante = fortune.pointsV
    else:
        orbe = ascendente.orbe
        element_name = 'ASCENDENTE'
        points_mandante = ascendente.pointsM
        points_visitante = ascendente.pointsV
    
    if (meioceu.orbe < orbe):
        orbe = meioceu.orbe
        element_name = 'MEIO-CÉU'
        points_mandante = meioceu.pointsM
        points_visitante = meioceu.pointsV
    
    if (lua.orbe < orbe):
        orbe = lua.orbe
        element_name = 'LUA'
        points_mandante = lua.pointsM
        points_visitante = lua.pointsV
    
    if (fifth_house.orbe < orbe):
        orbe = fifth_house.orbe
        element_name = 'CASA 5'
        points_mandante = fifth_house.pointsM
        points_visitante = fifth_house.pointsV
        
    aspects_result = []
    aspects_result.append('RESULTADO FINAL - ASPECTO DE '+element_name +' ORBE '+ convert_DecimalDegree_to_MinSec(orbe,3))

    if (points_mandante > points_visitante):
        sScore = ' - MANDANTE GANHA'
    elif (points_mandante < points_visitante):
        sScore = ' - VISITANTE GANHA'
    else:
        sScore = ' - EMPATE'
               
    aspects_result.append('TOTAL: '+ str(points_mandante) +'M x '+ str(points_visitante) +'V ' + sScore)

    return aspects_result
    #return points_mandante, points_visitante, points_mandante_v2, points_visitante_v2

def addPoints(elementName, elemento, angleASC, angleDSC, angleMC, angleFC, angle5th, angle11th, calc_type_planet):
    points_mandante = 0
    points_visitante = 0
    aspects_result = []
    orbe_elemento = 0

    for ind in range(len(elemento)):
        #se a opção de calcular for somente para planetas pessoais, desprezar os transpessoais
        if ((calc_type_planet == 'P') and (elemento[ind].type_planet == 'P')) or (calc_type_planet == 'T'):
            #acha o primeiro aspecto com um planeta
            #precisa verificar se é regente ou decano de algum ângulo
            ptM, ptV, message, placar = search_Regency_Decan_EgyptTerm(elemento, ind, angleASC, angleDSC, angleMC, angleFC, angle5th, angle11th)
            points_mandante = points_mandante + ptM
            points_visitante = points_visitante + ptV
            orbe_elemento = elemento[ind].degree_diff

            aspects_result.append(elementName +' '+  extend_name_aspects(elemento[ind].aspect) +' '+ portuguese_name_planets(elemento[ind].planet)  
                              +' ORBE '+ convert_DecimalDegree_to_MinSec(elemento[ind].degree_diff,3) +' '+elemento[ind].type_degree
                              +' ('+message+')'+ placar)
            
            elemento[ind].valid_aspect = True

            if (ptM != ptV):
                #se encontrou um ganhador, só pega o primeiro aspecto, depois despreza quaisquer aspectos que vierem
                break
            #break

    return points_mandante, points_visitante, aspects_result, orbe_elemento

def search_Regency_Decan_EgyptTerm(elemento, ind, angleASC, angleDSC, angleMC, angleFC, angle5th, angle11th):
    # se for conjunção, trígono ou sêxtil, ponto mandante, do contrário, visitante
    # lista de aspectos "positivos"
    positive_aspects = ["C", "S", "T"]

    points_mandante = 0
    points_visitante = 0
    nao_tem_nada = True
    bAscendant = False
    bDescendant = False
    message = ''
    placar = ''

    #Ascendente
    bAchou = False
    if (elemento[ind].type_planet == 'P'):
        if (elemento[ind].planet == angleASC.tradicional_regency):            
            message = 'REG de ASC'
            bAchou = True
    else:            
        if (elemento[ind].planet == angleASC.modern_regency):
            message = 'REG T de ASC - MANDANTE'
            bAchou = True
            
    if (bAchou):
        if (elemento[ind].aspect in positive_aspects):
            points_mandante = points_mandante + 1
        else:
            points_visitante = points_visitante + 1

        nao_tem_nada = False
        bAscendant = True

    if (elemento[ind].planet == angleASC.decan):
        if (message == ''):
            message = 'DEC de ASC'
        else:
            message = message + ' + DEC de ASC'

        if (elemento[ind].aspect in positive_aspects):
            points_mandante = points_mandante + 1
        else:
            points_visitante = points_visitante + 1

        nao_tem_nada = False
        bAscendant = True

    if (elemento[ind].planet == angleASC.egypt_term):
        if (message == ''):
            message = 'TERMO de ASC'
        else:
            message = message + ' + TERMO de ASC'

        if (elemento[ind].aspect in positive_aspects):
            points_mandante = points_mandante + 1
        else:
            points_visitante = points_visitante + 1

        nao_tem_nada = False
        bAscendant = True

    #Meio do Céu
    bAchou = False
    if (elemento[ind].type_planet == 'P'):
        if (elemento[ind].planet == angleMC.tradicional_regency):
            if (message == ''):
                message = 'REG de MC'
            else:
                message = message + ' + REG de MC'
            bAchou = True
    else:            
        if (elemento[ind].planet == angleMC.modern_regency):
            if (message == ''):
                message = 'REG T de MC'
            else:
                message = message + ' + REG T DE MC'
            bAchou = True
            
    if (bAchou):
        if (elemento[ind].aspect in positive_aspects):
            points_mandante = points_mandante + 1
        else:
            points_visitante = points_visitante + 1

        nao_tem_nada = False
        bAscendant = True

    if (elemento[ind].planet == angleMC.decan):
        if (message == ''):
            message = 'DEC de MC'
        else:
            message = message + ' + DEC de MC'

        if (elemento[ind].aspect in positive_aspects):
            points_mandante = points_mandante + 1
        else:
            points_visitante = points_visitante + 1

        nao_tem_nada = False
        bAscendant = True

    if (elemento[ind].planet == angleMC.egypt_term):
        if (message == ''):
            message = 'TERMO de MC'
        else:
            message = message + ' + TERMO de MC'

        if (elemento[ind].aspect in positive_aspects):
            points_mandante = points_mandante + 1
        else:
            points_visitante = points_visitante + 1

        nao_tem_nada = False
        bAscendant = True

    #Casa 5
    bAchou = False
    if (elemento[ind].type_planet == 'P'):
        if (elemento[ind].planet == angle5th.tradicional_regency):
            if (message == ''):
                message = 'REG de CASA 5'
            else:
                message = message + ' + REG de CASA 5'
            bAchou = True
    else:            
        if (elemento[ind].planet == angle5th.modern_regency):
            if (message == ''):
                message = 'REG T de CASA 5'
            else:
                message = message + ' + REG T DE CASA 5'
            bAchou = True
            
    if (bAchou):
        if (elemento[ind].aspect in positive_aspects):
            points_mandante = points_mandante + 1
        else:
            points_visitante = points_visitante + 1

        nao_tem_nada = False
        bAscendant = True

    if (elemento[ind].planet == angle5th.decan):
        if (message == ''):
            message = 'DEC de CASA 5'
        else:
            message = message + ' + DEC de CASA 5'

        if (elemento[ind].aspect in positive_aspects):
            points_mandante = points_mandante + 1
        else:
            points_visitante = points_visitante + 1

        nao_tem_nada = False
        bAscendant = True

    if (elemento[ind].planet == angle5th.egypt_term):
        if (message == ''):
            message = 'TERMO de CASA 5'
        else:
            message = message + ' + TERMO de CASA 5'

        if (elemento[ind].aspect in positive_aspects):
            points_mandante = points_mandante + 1
        else:
            points_visitante = points_visitante + 1

        nao_tem_nada = False
        bAscendant = True

    if (bAscendant):
        message = message + ' - MANDANTE'

    # Descendente
    bAchou = False
    if (elemento[ind].type_planet == 'P'):
        if (elemento[ind].planet == angleDSC.tradicional_regency):     
            if (message == ''):       
                message = 'REG de DSC'
            else:
                message = message + ' + REG de DSC'
            bAchou = True
    else:            
        if (elemento[ind].planet == angleDSC.modern_regency):
            message = 'REG T de DSC'
            if (message == ''):       
                message = 'REG T de DSC'
            else:
                message = message + ' + REG T de DSC'
            bAchou = True
            
    if (bAchou):
        if (elemento[ind].aspect in positive_aspects):
            points_visitante = points_visitante + 1                
        else:
            points_mandante = points_mandante + 1

        nao_tem_nada = False
        bDescendant = True

    if (elemento[ind].planet == angleDSC.decan):
        if (message == ''):
            message = 'DEC de DSC'
        else:
            message = message + ' + DEC de DSC'

        if (elemento[ind].aspect in positive_aspects):
            points_visitante = points_visitante + 1                
        else:
            points_mandante = points_mandante + 1

        nao_tem_nada = False
        bDescendant = True

    if (elemento[ind].planet == angleDSC.egypt_term):
        if (message == ''):
            message = 'TERMO de DSC'
        else:
            message = message + ' + TERMO de DSC'

        if (elemento[ind].aspect in positive_aspects):
            points_visitante = points_visitante + 1                
        else:
            points_mandante = points_mandante + 1

        nao_tem_nada = False
        bDescendant = True
    
    # FC
    bAchou = False
    if (elemento[ind].type_planet == 'P'):
        if (elemento[ind].planet == angleFC.tradicional_regency):            
            if (message == ''):
                message = 'REG de FC'
            else:
                message = message + '+ REG de FC'
            bAchou = True
    else:            
        if (elemento[ind].planet == angleFC.modern_regency):
            if (message == ''):
                message = 'REG T de FC'
            else:
                message = message + ' + REG T DE FC'
            bAchou = True
            
    if (bAchou):
        if (elemento[ind].aspect in positive_aspects):
            points_visitante = points_visitante + 1                
        else:
            points_mandante = points_mandante + 1

        nao_tem_nada = False
        bDescendant = True

    if (elemento[ind].planet == angleFC.decan):
        if (message == ''):
            message = 'DEC de FC'
        else:
            message = message + ' + DEC de FC'

        if (elemento[ind].aspect in positive_aspects):
            points_visitante = points_visitante + 1                
        else:
            points_mandante = points_mandante + 1

        nao_tem_nada = False
        bDescendant = True

    if (elemento[ind].planet == angleFC.egypt_term):
        if (message == ''):
            message = 'TERMO de FC'
        else:
            message = message + ' + TERMO de FC'

        if (elemento[ind].aspect in positive_aspects):
            points_visitante = points_visitante + 1                
        else:
            points_mandante = points_mandante + 1

        nao_tem_nada = False
        bDescendant = True
        
    # Casa 11
    bAchou = False
    if (elemento[ind].type_planet == 'P'):
        if (elemento[ind].planet == angle11th.tradicional_regency):            
            if (message == ''):
                message = 'REG de CASA 11'
            else:
                message = message + '+ REG de CASA 11'
            bAchou = True
    else:            
        if (elemento[ind].planet == angle11th.modern_regency):
            if (message == ''):
                message = 'REG T de CASA 11'
            else:
                message = message + ' + REG T DE CASA 11'
            bAchou = True
            
    if (bAchou):
        if (elemento[ind].aspect in positive_aspects):
            points_visitante = points_visitante + 1                
        else:
            points_mandante = points_mandante + 1

        nao_tem_nada = False
        bDescendant = True

    if (elemento[ind].planet == angle11th.decan):
        if (message == ''):
            message = 'DEC de CASA 11'
        else:
            message = message + ' + DEC de CASA 11'

        if (elemento[ind].aspect in positive_aspects):
            points_visitante = points_visitante + 1                
        else:
            points_mandante = points_mandante + 1

        nao_tem_nada = False
        bDescendant = True

    if (elemento[ind].planet == angle11th.egypt_term):
        if (message == ''):
            message = 'TERMO de CASA 11'
        else:
            message = message + ' + TERMO de CASA 11'

        if (elemento[ind].aspect in positive_aspects):
            points_visitante = points_visitante + 1                
        else:
            points_mandante = points_mandante + 1

        nao_tem_nada = False
        bDescendant = True

    if (bDescendant):
        message = message + ' - VISITANTE'

    if not(nao_tem_nada):
        # achou regência / decanato
        if (points_mandante > 0 and points_visitante > 0):
            placar = ' - '+ str(points_mandante) +'M x '+ str(points_visitante) +'V'
        elif (points_mandante > 0):
            placar = ' - '+ str(points_mandante) +'M'       
        else:
            placar = ' - '+ str(points_visitante) +'V'                    
    else:
        if (message == ''):
            message = 'NADA - EMPATE'
        else:
            message = message + ' NADA - EMPATE'

    return points_mandante, points_visitante, message, placar

###################################################################################################

##############################         FUNCTIONS FOR NAMES         ################################
def extend_name_aspects(aspect):
    name_aspect = aspect.upper()
    match name_aspect:
        case 'C':
            return "CONJUNÇÃO"
        case 'S':
            return "SÊXTIL"
        case 'Q':
            return "QUADRATURA"
        case 'T':
            return "TRÍGONO"
        case 'O':
            return "OPOSIÇÃO"
        case 'CONJUNCTION':
            return "CONJUNÇÃO"
        case 'SEXTILE':
            return "SÊXTIL"
        case 'SQUARE':
            return "QUADRATURA"
        case 'TRINE':
            return "TRÍGONO"
        case 'OPPOSITION':
            return "OPOSIÇÃO"

def portuguese_name_planets(planet):
    name_planet = planet.lower()
    match name_planet:
        case 'sun':
            return "Sol"
        case 'moon':
            return "Lua"
        case 'mercury':
            return "Mercúrio"
        case 'venus':
            return "Vênus"
        case 'mars':
            return "Marte"
        case 'jupiter':
            return "Júpiter"
        case 'saturn':
            return "Saturno"
        case 'uranus':
            return "Urano"
        case 'neptune':
            return "Netuno"
        case 'pluto':
            return "Plutão"

def portuguese_name_signs(sign):
    name_sign = sign.lower()
    match name_sign:
        case 'aries':
            return "Aries"
        case 'taurus':
            return "Touro"
        case 'gemini':
            return "Gemeos"
        case 'cancer':
            return "Cancer"
        case 'leo':
            return "Leão"
        case 'virgo':
            return "Virgem"
        case 'libra':
            return "Libra"
        case 'scorpio':
            return "Escorpiao"
        case 'sagittarius':
            return "Sagitario"
        case 'capricorn':
            return "Capricornio"
        case 'aquarius':
            return "Aquario"
        case 'pisces':
            return "Peixes"
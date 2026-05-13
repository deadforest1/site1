from django.shortcuts import render

my_info = {
    'fio': 'Исупова Виктория Петровна',  
    'photo': 'IMG_2035 1 2.png',  
    'email': 'vraevskaa297@gmail.com',
    'phone': '+7 (985) 286-98-78'
}

program_info = {
    'name': 'Когнитивная нейробиология',
    'description': 'Сетевая программа реализуется совместно со Сколковским институтом науки и технологий (Сколтех), направлена на подготовку мультидисциплинарных специалистов в области современной молекулярной биологии, нейрофизиологии и когнитивных наук. Программа включает в себя интенсивную научно-исследовательскую подготовку.'
}


supervisor_info = {
    'fio': 'Мартынова Ольга Владимировна',
    'photo': '4244-c7122189-bc4e-41db-a7aa-9485d15b5dc4.jpeg',
    'email': ''
}


manager_info = {
    'fio': 'Алимуродова Шахло Бахтиёр Кизи',
    'photo': '2113381-7f360dc5-1f69-4adc-8c51-0a7c94c7c8ab.jpeg',
    'email': ''
}

classmates_info = [
    {
        'fio': 'Соня Краснова',
        'photo': 'Снимок экрана 2026-02-26 в 09.33.31.png',
        'email': 'whoislaisa@gmail.com',
        'phone': '8 917 777 77 77',
        'city': 'Moscow',
    },
    {
        'fio': 'Элла Липатова',
        'photo': 'Снимок экрана 2026-02-26 в 10.36.35.png',
        'email': 'happypillsqueen@gmail.com',
        'phone': '8 915 000 00 00',
    },
    {
        'fio': 'Женя Липатов',
        'photo': 'Иллюстрация_без_названия 1 30.png',
        'email': 'jeansato666@gmail.com',
        'phone': '8 800 555 35 35',
    },
    {
        'fio': 'Анна Волкова',
        'photo': 'Иллюстрация_без_названия 109.png',
        'email': 'ubermensch137@gmail.com',
        'phone': '8 985 137 13 17',
    }
 ]


def home(request):
    return render(request, 'main/home.html')

def page1(request):
    context = {
        'active_page': 'page1',
        'title': 'Сайт содержит',
        'items': ['Пункт 1', 'Пункт 2', 'Пункт 3'],
        'nested_items': [
            ['Вложенный 1.1', 'Вложенный 1.2'],
            ['Вложенный 2.1', 'Вложенный 2.2'],
        ]
    }
    return render(request, 'main/page1.html', context)

def page2(request):
    context = {'title': 'Страница 2',
               'active_page': 'page2'}
    return render(request, 'main/page2.html', context)

def page3(request):
    context = {
        'title': 'Я и моя образовательная программа',
        'my_info': my_info,
        'program_info': program_info,
        'supervisor_info': supervisor_info,
        'manager_info': manager_info,
        'classmates_info': classmates_info,
        'active_page': 'page3'
    }

    return render(request, 'main/page3.html', context)

def page4(request):
    result = False
    companies_data = None
    error = None
    
    if request.method == 'POST':
        
        companies = request.POST.get('companies', '').strip()
        days_str = request.POST.get('days', '').strip()
        max_days_str = request.POST.get('max_days', '').strip()
        
        
        if companies and days_str and max_days_str:
            try:
                
                companies_list = companies.split()
                days_list = [int(d) for d in days_str.split()]
                max_days = int(max_days_str)
                
                
                if len(companies_list) != len(days_list):
                    error = "Количество компаний должно совпадать с количеством дней!"
                else:
                    negative_days = [d for d in days_list if d <= 0]
                    if negative_days:
                        error = f"Количество дней должно быть положительным числом! Найдены отрицательные или нулевые значения"
                    elif max_days <=0:
                        error = f"Максимальное количество дней должно быть положительным числом!"
                    else: 
                     companies_data = []
                     for i in range(len(companies_list)):
                        if days_list[i] <= max_days:
                            companies_data.append({
                                'name': companies_list[i],
                                'days': days_list[i]
                            })
                    
                    if companies_data == []:
                        result = True 
                        
                        
            except ValueError:
                error = "Дни должны быть числами!"
        else:
            error = "Заполните все поля!"
    
    context = {
        'title': 'Задача 4: Фильтрация транспортных компаний',
        'result': result,
        'companies_data': companies_data,
        'error': error,
        'active_page': 'page4'
        
    }
    return render(request, 'main/page4.html', context)

def page5(request):
   
    result = None
    error = None
    input_data = request.GET.get('data', '')
    parsed_data = []
    
    if input_data:
        try:
            
            persons = input_data.split('; ')
            
            for person in persons:
                if not person.strip():
                    continue
                    
                name_part, incomes_part = person.split(': ')
                name = name_part.strip()
                
                
                incomes = [int(x.strip()) for x in incomes_part.split(', ')]
                
               
                if len(incomes) != 3:
                    error = f"У {name} должно быть ровно 3 дохода!"
                    break
                
                
                if any(inc <= 0 for inc in incomes):
                    error = f"Доходы должны быть положительными числами!"
                    break
                
                
                
                max = incomes[0]
                for i in incomes: 
                    if i > max:
                        max = i

                avg_income = round(sum(incomes) / len(incomes))
                
                parsed_data.append((name, avg_income, max))
            
            if not error and parsed_data:
                result = parsed_data
                
        except ValueError:
            error = "Ошибка в формате данных!"
        
    
    context = {
        'title': 'Задача 5: Средний доход респондентов',
        'result': result,
        'error': error,
        'input_data': input_data,
    }
    return render(request, 'main/page5.html', context)


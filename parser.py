#счётчики:
ip_counts = {} #IP-адрес
status_counts = {} #статус код
path_counts = {} #путь
total_bytes = 0 #сумма размеров ответов
total_requests = 0 #обработанные запросы
with open('logs.txt', 'r', encoding='utf-8') as f:
    for line in f: #читаем файл по одной строке
        line = line.strip()  #убираем пробелы по краям
        if line == '': #пропускаем пустые строки
            continue
        parts = line.split()#режем по пробелам
        if len(parts) < 8: #если у нас строка меньше(короче нужного,то мы ее пропускаем)
            continue
        ip = parts[0] #2 IP-адрес
        path = parts[4]#2 путь
        status = parts[6]#2 статус код (оставляем его строкой)
        if parts[7].isdigit():#2 размер (может быть "-", считаем 0)
            size = int(parts[7])
        else:
            size = 0
        total_requests += 1 #тут мы считаем сколько у нас всего запросов
        total_bytes += size #считаем общий размер

        #по шаблону из лекции get(ключ, 0) + 1
        ip_counts[ip] = ip_counts.get(ip, 0) + 1
        status_counts[status] = status_counts.get(status, 0) + 1
        path_counts[path] = path_counts.get(path, 0) + 1

#сортировка по количеству от большего к меньшему
top_ips = sorted(ip_counts.items(), key=lambda item: item[1], reverse=True)
top_status = sorted(status_counts.items(), key=lambda item: item[1], reverse=True)
top_paths = sorted(path_counts.items(), key=lambda item: item[1], reverse=True)

print('Топ-5 IP-адресов:')
for ip, count in top_ips[:5]: #первые 5 (или меньше)
    percent = round(count / total_requests * 100, 1)
    print(f'{ip} — {count} запросов ({percent}%)')

print('Статус-коды:')
for status, count in top_status:
    percent = round(count / total_requests * 100, 1)
    print(f'{status} — {count} запросов ({percent}%)')

print('Самые популярные пути:')
for path, count in top_paths[:3]: #первые 3
    print(f'{path} — {count} запросов')

print(f'Общий размер ответа: {total_bytes} байт')

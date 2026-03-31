def get_cpu_usage():
    query = 'avg(rate(node_cpu_seconds_total{mode!="idle"}[1m])) * 100'

    response = requests.get(
        f"{PROMETHEUS_URL}/api/v1/query",
        params={"query": query}
    )

    data = response.json()

    if data['data']['result']:
        cpu = float(data['data']['result'][0]['value'][1])
        print(f"CPU Usage: {cpu:.2f}%")
    else:
        print("No CPU data")

from django.shortcuts import render

def menu_principal(request):
    retos = []
    semana_inicio = 2
    
    # Generamos los 12 retos dinámicamente con su respectiva semana
    for i in range(1, 13):
        # Los primeros 8 serán Django Puro (1 al 8) y los últimos 4 serán React (9 al 12)
        tipo = "Django Puro" if i <= 8 else "ReactJS + API Django"
        color = "primary" if i <= 8 else "success"
        
        retos.append({
            'numero': i,
            'semana': semana_inicio + (i - 1),  # Reto 1 -> Semana 2, Reto 2 -> Semana 3, etc.
            'tipo': tipo,
            'color': color,
            'descripcion': f"Interfaz dinámica y desarrollo correspondiente al Reto {i}." if i > 8 else f"Descripción breve de lo que hace el Reto {i}."
        })

    return render(request, 'menu.html', {'retos': retos})
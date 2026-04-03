// Configuración general del documento
#set page(paper: "a4", margin: (x: 1.5cm, y: 1.5cm))
#set text(font: "Helvetica", size: 10pt)

// Personalización del estilo de los encabezados (Azul moderno)
#show heading: it => [
  #set text(fill: rgb("2A52BE"), size: 14pt, weight: "bold")
  #block()[
    #it
    #v(-0.5em)
    #line(length: 100%, stroke: 1pt + rgb("2A52BE"))
  ]
]

// --- ENCABEZADO ---
#align(center)[
  #text(size: 24pt, weight: "bold")[{{ personal_info.name }}] \
  #v(0.5em)
  #text(size: 11pt, fill: gray)[{{ personal_info.title }}] \
  #v(0.5em)
]

#v(1em)

// --- RESUMEN ---
#heading[Perfil Profesional]
{{ profile }}

#v(1em)

// --- EXPERIENCIA ---
#heading[Experience]

{% for job in experience %}
*{{ job.company }}* #h(1fr) *{{ job.location }}* \
_{{ job.role }}_ #h(1fr) _{{ job.dates }}_
{% for highlight in job.highlights %}
- {{ highlight }}
{% endfor %}

{% endfor %}
#v(1em)

// --- EDUCACIÓN ---
#heading[Educación]

{% for edu in education %}
*{{ edu.institution }}* #h(1fr) *{{ edu.location }}* \
_{{ edu.degree }}_ #h(1fr) _{{ edu.dates }}_
{% endfor %}

#v(1em)

// --- HABILIDADES ---
#heading[Habilidades Técnicas]

{% for skill in skills %}
- *{{ skill.category }}:* {{ skill.items }}
{% endfor %}
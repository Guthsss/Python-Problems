# Python Problems

Repositório de exercícios de programação em Python, organizado por tópicos. O projeto reúne problemas da Hyperskill que não são abertos junto ao projeto selecionado na plataforma.

## Requisitos

- Python 3.10, conforme os metadados do curso.
- PyCharm é opcional, mas pode ser usado para editar os arquivos e trabalhar com os exercícios.

## Organização

```text
Topics/
└── <Tópico>/
    └── <Exercício>/
        ├── main.py
        ├── task.html
        ├── task-info.yaml
        └── task-remote-info.yaml
```

Cada pasta de exercício contém o arquivo Python a ser resolvido e, quando disponíveis, o enunciado e os metadados da tarefa. `course-info.yaml` guarda os metadados gerais do curso.

Os tópicos atualmente incluem **Variables** e **Conversion to boolean**.

## Como trabalhar nos exercícios

1. Escolha um exercício dentro de `Topics/`.
2. Leia o enunciado em `task.html`.
3. Implemente ou complete a solução em `main.py`, seguindo as instruções específicas do exercício.
4. Valide a solução pelo verificador da tarefa no PyCharm/Hyperskill, quando disponível.

As soluções são independentes e podem depender do verificador da plataforma; portanto, não há um comando único para executar ou testar todos os exercícios.
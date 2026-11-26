\documentclass[12pt,a4paper]{article}

\usepackage[T2A]{fontenc}
\usepackage[utf8]{inputenc}
\usepackage[russian]{babel}
\usepackage{geometry}
\geometry{margin=2.5cm}
\usepackage{enumitem}
\usepackage{hyperref}
\usepackage{parskip}

\title{
    \textbf{IMAGE ENCODER AND DECODER}\\[0.5em]
    \large Шифратор и дешифратор изображения с помощью алгоритма
    <<окрошка из кошки>>
}
\author{}
\date{}

\begin{document}

\maketitle

\section*{О проекте}

Программа принимает на вход изображение, которое либо шифруется, либо
дешифруется в зависимости от цели пользователя. В основе алгоритма
шифрования лежит алгоритм <<окрошка из кошки>>, который перемешивает
пиксели так, чтобы нельзя было разобрать, что изображено на фото.
Далее для усложнения сложности шифра добавляется смещение цветовой
палитры с помощью полиалфавитного шифра. При дешифровке все операции
происходят в обратном порядке.

\section*{Особенности}

\begin{enumerate}[leftmargin=*]
    \item \textbf{Шифрование изображения:} используется алгоритм
    перемешивания <<окрошка из кошки>> и полиалфавитное шифрование
    для смещения цветового спектра для увеличения сложности алгоритма.

    \item \textbf{Количество ключей шифрования:} для шифрования
    используется 3 ключа шифрования.

    \item \textbf{Вывод входного и выходного изображения:} с помощью
    библиотеки выведены изображение, которое подаётся на вход для
    последующей обработки, и изображение после обработки.

    \item \textbf{Безопасный вход:} имеется защита от неверного ввода
    пользователя.
\end{enumerate}

\section*{Структура проекта}

\begin{verbatim}
PythonProject2/
├── README.md
├── requirements.txt
├── arnold's cat map.py
└── results/
\end{verbatim}

\section*{Установка и запуск}

\begin{enumerate}[leftmargin=*]
    \item Установите зависимости:
\begin{verbatim}
pip install -r requirements.txt
\end{verbatim}

    \item Запустите \texttt{main.py}:
\begin{verbatim}
python arnold's cat map.py
\end{verbatim}

    \item Следуйте инструкциям в консоли:
    \begin{enumerate}[label=\alph*)]
        \item Введите цифру 1 (шифровка) или 2 (дешифровка).
        \item Введите 1 ключ шифрования --- число.
        \item Введите 2 ключ шифрования --- число от 1 до 30.
        \item Введите 3 ключ шифрования --- кодовое слово.
    \end{enumerate}

    \item Результат сохраняется в папку \texttt{results}.
\end{enumerate}

\end{document}
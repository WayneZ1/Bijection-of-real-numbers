from manim import *
import math

class RationalProofAxes(Scene):
    def construct(self):
        
        # 1. Настройка шаблона
        
        russian_template = TexTemplate(
            tex_compiler="xelatex",
            output_format=".xdv",
            preamble=r"""
\usepackage{amsmath}
\usepackage{amssymb}
\usepackage[english,russian]{babel}
\usepackage{fontspec}
\setmainfont{Arial}
"""
        )

        
        # 2. Определение счётности
        
        def_title = Tex("Что такое счётное множество?", tex_template=russian_template, color=YELLOW).scale(0.9)
        def_title.to_edge(UP, buff=1.5)
        
        def_text = Tex(
            "Множество называется \\textbf{счётным}, если между ним\\\\",
            "и множеством натуральных чисел $\\mathbb{N}$ (1, 2, 3...)\\\\",
            "можно установить \\textbf{биекцию}."
            , tex_template=russian_template
        ).scale(0.8).next_to(def_title, DOWN, buff=0.8)

        self.play(Write(def_title), run_time=1.5)
        self.play(Write(def_text), run_time=3)
        self.wait(6) 
        self.play(FadeOut(def_title), FadeOut(def_text))

        
        # 3. Определение биекции
        
        bij_title = Tex("Что такое биекция?", tex_template=russian_template, color=YELLOW).scale(0.9)
        bij_title.to_edge(UP, buff=1.5)
        
        bij_text = Tex(
            "\\textbf{Биекция} — это взаимно однозначное соответствие.\\\\",
            "Каждому элементу первого множества должен соответствовать\\\\",
            "ровно один элемент второго множества, и наоборот.\\\\",
            "\\vspace{0.5cm}",
            "(Грубо говоря: мы должны пересчитать всё \\textbf{без пропусков} и \\textbf{без повторений})."
            , tex_template=russian_template
        ).scale(0.8).next_to(bij_title, DOWN, buff=0.8)

        self.play(Write(bij_title), run_time=1.5)
        self.play(Write(bij_text), run_time=4)
        self.wait(7) 
        self.play(FadeOut(bij_title), FadeOut(bij_text))

        
        # 4. Формулировка теоремы
        
        theorem_title = Tex("Теорема о счётности $\\mathbb{Q}$", tex_template=russian_template, color=YELLOW).scale(0.9)
        theorem_title.to_edge(UP, buff=1.5)

        theorem_text = Tex(
            "Множество всех рациональных чисел $\\mathbb{Q}$ является счётным."
            , tex_template=russian_template
        ).scale(0.85).next_to(theorem_title, DOWN, buff=0.5)

        theorem_sub = Tex(
            "Любое $r \\in \\mathbb{Q}$ представимо в виде дроби $\\frac{p}{q}$, где $p \\in \\mathbb{Z}$ (целое), $q \\in \\mathbb{N}$ (натуральное).\\\\",
            "Расположим все такие пары $(p, q)$ на координатной плоскости.\\\\",
            "Мы докажем теорему, выстроив через эти точки единую линию,\\\\",
            "которая занумерует каждую уникальную дробь ровно один раз."
            , tex_template=russian_template
        ).scale(0.65).set_color(LIGHT_GREY).next_to(theorem_text, DOWN, buff=0.8)

        self.play(Write(theorem_title), Write(theorem_text), run_time=2)
        self.play(Write(theorem_sub), run_time=3)
        self.wait(8) # Пауза побольше для чтения сложного текста
        self.play(FadeOut(theorem_title), FadeOut(theorem_text), FadeOut(theorem_sub))

        
        # 5. Построение системы координат
        
        axes = Axes(
            x_range=[-4.5, 4.5, 1],
            y_range=[0, 4.5, 1], 
            x_length=10,
            y_length=4.5,
            axis_config={"include_numbers": False, "color": DARK_GREY, "stroke_opacity": 0.4}
        ).shift(DOWN * 0.5)

        x_label = Tex("Числитель $p$", tex_template=russian_template, color=GREY).scale(0.6).next_to(axes.x_axis, RIGHT)
        y_label = Tex("Знаменатель $q$", tex_template=russian_template, color=GREY).scale(0.6).next_to(axes.y_axis, UP)
        
        self.play(Create(axes), Write(x_label), Write(y_label), run_time=2)

        
        # 6. Генерация обхода (только те точки, что в пути)
        
        path = [(0, 1)]
        for k in range(1, 4): 
            if k % 2 != 0: 
                for y in range(1, k+2): path.append((k, y))
                for x in range(k-1, -k-1, -1): path.append((x, k+1))
                for y in range(k, 0, -1): path.append((-k, y))
            else: 
                for y in range(1, k+2): path.append((-k, y))
                for x in range(-k+1, k+1): path.append((x, k+1))
                for y in range(k, 0, -1): path.append((k, y))
        
        path.append((-4, 1))

        # Создаем и показываем ТОЛЬКО дроби из пути
        fractions = {}
        frac_mobjects = VGroup()
        for (p, q) in path:
            pos = axes.c2p(p, q)
            frac = MathTex(rf"\frac{{{p}}}{{{q}}}", tex_template=russian_template).scale(0.65)
            frac.move_to(pos)
            fractions[(p, q)] = frac
            frac_mobjects.add(frac)
        
        self.play(FadeIn(frac_mobjects), run_time=2)
        self.wait(1)

        
        # 7. Анимация непрерывной линии и счётчика
        
        n_text = MathTex("n = ", tex_template=russian_template).scale(0.9)
        n_counter = Integer(1).set_color(YELLOW)
        n_label = VGroup(n_text, n_counter).arrange(RIGHT)
        n_label.to_corner(UL, buff=0.5)

        skip_info = Tex("Сократимые дроби пропускаем", color=RED, tex_template=russian_template).scale(0.6)
        skip_info.next_to(n_label, DOWN, aligned_edge=LEFT)

        self.play(Write(n_label), Write(skip_info))

        path_lines = VGroup()
        crosses = VGroup()
        counter_val = 1

        for i, (p, q) in enumerate(path):
            frac = fractions[(p, q)]
            
            if i > 0:
                prev_p, prev_q = path[i-1]
                prev_frac = fractions[(prev_p, prev_q)]
                line = Line(prev_frac.get_center(), frac.get_center(), color="#4CB3D2", stroke_width=2.5)
                line.set_z_index(-1) 
                path_lines.add(line)
                self.play(Create(line), run_time=0.15)

            box = SurroundingRectangle(frac, color=YELLOW, buff=0.08)
            self.play(Create(box), run_time=0.15)

            if math.gcd(abs(p), q) == 1:
                self.play(
                    frac.animate.set_color(GREEN), 
                    n_counter.animate.set_value(counter_val), 
                    run_time=0.2
                )
                counter_val += 1
            else:
                cross = Cross(frac, stroke_color=RED, stroke_width=3)
                crosses.add(cross)
                self.play(
                    Create(cross), 
                    frac.animate.set_color(DARK_GREY), 
                    run_time=0.2
                )
            
            self.play(FadeOut(box), run_time=0.1)

        self.wait(2)

        
        # 8. Финальный вывод
        
        conclusion = Tex(
            "Алгоритм охватывает всю плоскость без пропусков.\\\\",
            "Каждое уникальное число получило номер.\\\\",
            "Следовательно, множество $\\mathbb{Q}$ счётно!",
            tex_template=russian_template
        ).scale(0.8).set_color(YELLOW)
        
        conclusion_bg = BackgroundRectangle(conclusion, color=BLACK, fill_opacity=0.85, buff=0.3)
        final_group = VGroup(conclusion_bg, conclusion).move_to(ORIGIN)
        
        background_elements = VGroup(axes, x_label, y_label, path_lines, crosses, frac_mobjects)

        self.play(
            background_elements.animate.set_opacity(0.2),
            FadeOut(skip_info),
            FadeOut(n_label),
            FadeIn(final_group), 
            run_time=2
        )
        self.wait(8)
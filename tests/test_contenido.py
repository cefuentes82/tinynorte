import tempfile
import unittest
from pathlib import Path

from ayudas import FECHA_VIGENTE, RAIZ_REPO, construir_plugin_bueno
from validar import (DESCARGO, ETIQUETAS_MENU, contar_palabras_fuera_de_codigo,
                             fecha_hablada, leer_frontmatter, problemas_bitacora,
                             problemas_de_oido, problemas_oido_bitacora, problemas_readme,
                             problemas_referencias, problemas_skill, validar)


class Base(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.p = construir_plugin_bueno(Path(self._tmp.name))
        self.refs = self.p / "skills" / "tinynorte" / "references"

    def cambiar(self, ruta, viejo, nuevo=""):
        t = ruta.read_text(encoding="utf-8")
        self.assertIn(viejo, t)
        ruta.write_text(t.replace(viejo, nuevo), encoding="utf-8")

    def assertProblema(self, problemas, texto):
        self.assertTrue(any(texto in x for x in problemas),
                        f"{texto!r} no está en {problemas}")


class TestPalabras(unittest.TestCase):
    def test_cuenta_palabras_sin_bloques_de_codigo(self):
        t = "uno dos\n```\n" + " ".join(["x"] * 10) + "\n```\ntres\n"
        self.assertEqual(contar_palabras_fuera_de_codigo(t), 3)

    def test_frontmatter_lee_pares_de_un_renglon(self):
        self.assertEqual(leer_frontmatter("---\nname: a\ndescription: b c\n---\ncuerpo"),
                         {"name": "a", "description": "b c"})


class TestReadme(Base):
    def test_bueno(self):
        self.assertEqual(problemas_readme(self.p), [])

    def test_readme_ausente(self):
        (self.p / "README.md").unlink()
        self.assertProblema(problemas_readme(self.p), "readme:")

    def test_readme_necesita_40_palabras(self):
        (self.p / "README.md").write_text(DESCARGO["es"] + "\n" + DESCARGO["en"]
                                          + "\n" + DESCARGO["zh"], encoding="utf-8")
        self.assertProblema(problemas_readme(self.p), "40 palabras")

    def test_readme_necesita_descargo_en_tres_idiomas(self):
        self.cambiar(self.p / "README.md", DESCARGO["zh"], "")
        self.assertProblema(problemas_readme(self.p), "descargo")

    def test_readme_rechaza_promesa_de_ritmo(self):
        self.cambiar(self.p / "README.md", "tinynorte te explica",
                     "Cada semana tinynorte te explica")
        self.assertProblema(problemas_readme(self.p), "ritmo")

    def test_readme_rechaza_promesa_en_chino(self):
        self.cambiar(self.p / "README.md", "可以直接转发的回答。", "每周更新。")
        self.assertProblema(problemas_readme(self.p), "ritmo")

    def test_readme_necesita_los_cuatro_ejemplos_y_encabezados_de_ayuda(self):
        self.cambiar(self.p / "README.md", "我的技能去哪儿了？", "")
        self.assertProblema(problemas_readme(self.p), "ejemplo")
        self.cambiar(self.p / "README.md", "## If you help someone", "")
        self.assertProblema(problemas_readme(self.p), "encabezado")

    def test_readme_trae_la_fecha_vigente_hablada_en_tres_idiomas(self):
        for idioma, hablada in (("es", "16 de noviembre de 2026"),
                                ("en", "November 16, 2026"),
                                ("zh", "2026 年 11 月 16 日")):
            with self.subTest(idioma):
                self.assertEqual(hablada, fecha_hablada(FECHA_VIGENTE, idioma))
                self.cambiar(self.p / "README.md", hablada, "1 de enero de 2020")
                self.assertProblema(problemas_readme(self.p), hablada)
                self.cambiar(self.p / "README.md", "1 de enero de 2020", hablada)

    def test_readme_exige_la_vara_del_oido(self):
        (self.p / "README.md").write_text(
            (self.p / "README.md").read_text(encoding="utf-8")
            + "\nAbre Plugins > Mostrar todo.\n", encoding="utf-8")
        self.assertProblema(problemas_readme(self.p), "ruta")

    def test_selector_de_idiomas_en_tres_renglones(self):
        lineas = (RAIZ_REPO / "tinynorte" / "README.md").read_text(encoding="utf-8").splitlines()
        for inicio in ("- Español:", "- English:", "- 中文："):
            with self.subTest(inicio):
                self.assertEqual(sum(l.startswith(inicio) for l in lineas), 1)


class TestSkill(Base):
    def skill(self):
        return self.p / "skills" / "tinynorte" / "SKILL.md"

    def test_bueno(self):
        self.assertEqual(problemas_skill(self.p), [])

    REGLAS_DE_VOZ = ("never with `>`", "in full words for the month", "just ask in your own words",
                     "only once, at the very end", "Never rely on screen position",
                     "at most three short sentences", "at most three skills",
                     "only if the person asks about an enterprise")

    def test_skill_trae_las_reglas_de_voz(self):
        texto = (RAIZ_REPO / "tinynorte" / "skills" / "tinynorte" / "SKILL.md").read_text(encoding="utf-8")
        for frase in self.REGLAS_DE_VOZ:
            with self.subTest(frase=frase):
                self.assertIn(frase, texto)

    def test_ejemplos_sin_cita_salvo_el_de_pasar(self):
        texto = (RAIZ_REPO / "tinynorte" / "skills" / "tinynorte" / "SKILL.md").read_text(encoding="utf-8")
        ejemplos = texto.split("## Examples", 1)[1].splitlines()
        mama = next(i for i, l in enumerate(ejemplos) if "Mi mamá dice" in l)
        citas = [i for i, l in enumerate(ejemplos) if l.startswith(">")]
        self.assertTrue(citas)
        self.assertTrue(all(i > mama for i in citas), "hay una cita antes del ejemplo de pasar")

    def test_skill_description_es_texto_de_un_renglon(self):
        self.skill().write_text("---\nname: tinynorte\ndescription:\n  - uno\n  - dos\n---\n"
                                + " ".join(ETIQUETAS_MENU)
                                + " references/bitacora.md references/conceptos.md"
                                " references/donde-corre.md\n", encoding="utf-8")
        self.assertProblema(problemas_skill(self.p), "description")

    def _con_frontmatter(self, fm, cuerpo=""):
        base = (" ".join(ETIQUETAS_MENU) + " references/bitacora.md references/conceptos.md"
                " references/donde-corre.md\n")
        self.skill().write_text(f"---\nname: tinynorte\n{fm}---\n{cuerpo}{base}",
                                encoding="utf-8")

    def test_description_en_bloque_o_continuada_da_problema(self):
        for fm in ("description: |\n  uno\n", "description: >-\n  uno\n",
                   "description: uno\n  dos\n"):
            with self.subTest(fm=fm):
                self._con_frontmatter(fm)
                self.assertProblema(problemas_skill(self.p), "description")

    def test_description_repetida_en_el_cuerpo_no_cuenta(self):
        self._con_frontmatter("description: uno\n", "description: otra\n  sangrada\n")
        self.assertEqual(problemas_skill(self.p), [])

    def test_description_sin_comillas_con_dos_puntos_o_almohadilla_da_problema(self):
        for fm in ("description: uno: dos\n", "description: uno #dos\n",
                   "description: termina en dos puntos:\n"):
            with self.subTest(fm=fm):
                self._con_frontmatter(fm)
                pr = problemas_skill(self.p)
                self.assertProblema(pr, "sin comillas")
                self.assertTrue(all(x.startswith("skill:") for x in pr))

    def test_description_que_no_rompe_el_yaml_vale(self):
        for fm in ('description: "uno: dos #tres"\n', "description: 'uno: dos #tres'\n",
                   'description: "dice \\"hola\\": sí"\n', "description: 'it''s: sí'\n",
                   "description: ver https://x.y/z\n"):
            with self.subTest(fm=fm):
                self._con_frontmatter(fm)
                self.assertEqual(problemas_skill(self.p), [])

    def test_description_que_empieza_con_caracter_que_yaml_no_acepta_da_problema(self):
        for fm in ("description: #empieza con almohadilla\n",
                   "description:  # solo comentario\n",
                   "description: %x\n", "description: @x\n", "description: `x\n"):
            with self.subTest(fm=fm):
                self._con_frontmatter(fm)
                self.assertProblema(problemas_skill(self.p), "skill: description")

    def test_description_con_comilla_interna_sin_escapar_da_problema(self):
        for fm in ('description: "dice "hola" y se va"\n', "description: 'it's'\n"):
            with self.subTest(fm=fm):
                self._con_frontmatter(fm)
                self.assertProblema(problemas_skill(self.p), "comilla interna")

    def test_skill_menciona_sus_tres_referencias(self):
        self.cambiar(self.skill(), "references/donde-corre.md")
        self.assertProblema(problemas_skill(self.p), "donde-corre.md")

    def test_skill_trae_las_12_etiquetas_de_menu(self):
        self.assertEqual(len(ETIQUETAS_MENU), 12)
        self.cambiar(self.skill(), "连接器")
        self.assertProblema(problemas_skill(self.p), "连接器")


class TestBitacora(Base):
    def bita(self):
        return self.refs / "bitacora.md"

    def test_bueno(self):
        self.assertEqual(problemas_bitacora(self.p), [])

    def test_bitacora_necesita_vigente_al(self):
        self.cambiar(self.bita(), f"Vigente al: {FECHA_VIGENTE}")
        self.assertProblema(problemas_bitacora(self.p), "Vigente al")

    def test_entrada_necesita_todos_sus_campos(self):
        self.cambiar(self.bita(), "- 变了什么: ", "- otra cosa: ")
        pr = problemas_bitacora(self.p)
        self.assertProblema(pr, "变了什么")
        self.assertProblema(pr, "Personalizar reúne tus ajustes")
        self.assertTrue(all(x.startswith("bitacora:") for x in pr))

    def test_entrada_con_campos_en_desorden(self):
        t = self.bita().read_text(encoding="utf-8")
        a, b = "- Aplica a: todos los planes\n", "- Nombres: ES Personalizar · EN Customize · ZH 自定义\n"
        self.bita().write_text(t.replace(a + b, b + a), encoding="utf-8")
        self.assertProblema(problemas_bitacora(self.p), "orden")

    def test_nombres_en_tres_idiomas(self):
        self.cambiar(self.bita(), " · ZH 自定义")
        self.assertProblema(problemas_bitacora(self.p), "Nombres")

    def test_encabezado_mal_formado(self):
        self.cambiar(self.bita(), "## 2026-11-10 → ", "## ayer → ")
        self.assertProblema(problemas_bitacora(self.p), "encabezado")

    def test_sin_entradas(self):
        self.bita().write_text(f"Vigente al: {FECHA_VIGENTE}\n", encoding="utf-8")
        self.assertProblema(problemas_bitacora(self.p), "entrada")

    def test_fuentes_de_ayuda_en_tres_idiomas(self):
        self.cambiar(self.bita(), " https://support.claude.com/zh-CN/articles/1234567")
        self.assertProblema(problemas_bitacora(self.p), "1234567")

    def test_fuentes_de_ayuda_con_otro_articulo_no_cubre(self):
        self.cambiar(self.bita(), "zh-CN/articles/1234567", "zh-CN/articles/7654321")
        self.assertProblema(problemas_bitacora(self.p), "1234567")

    def test_entrada_necesita_fecha_de_consulta_y_estado(self):
        self.cambiar(self.bita(), f"(consultadas {FECHA_VIGENTE})")
        self.assertProblema(problemas_bitacora(self.p), "consulta")
        self.cambiar(self.bita(), "reemplazada por: ninguna")
        self.assertProblema(problemas_bitacora(self.p), "Estado")

    def test_consultada_en_singular_vale(self):
        self.cambiar(self.bita(), "(consultadas", "(consultada")
        self.assertEqual(problemas_bitacora(self.p), [])

    def test_fuentes_necesita_liga_https(self):
        t = self.bita().read_text(encoding="utf-8")
        self.bita().write_text(t.replace("https://", "http://"), encoding="utf-8")
        self.assertProblema(problemas_bitacora(self.p), "https")


class TestReferencias(Base):
    def test_bueno(self):
        self.assertEqual(problemas_referencias(self.p), [])

    def test_referencias_traen_fecha_de_consulta_y_liga(self):
        f = self.refs / "conceptos.md"
        f.write_text("Sin nada.\n", encoding="utf-8")
        pr = problemas_referencias(self.p)
        self.assertProblema(pr, "conceptos.md")
        self.assertTrue(all(x.startswith("referencias:") for x in pr))
        self.assertEqual(len(pr), 2)

    def test_referencia_ausente(self):
        (self.refs / "donde-corre.md").unlink()
        self.assertProblema(problemas_referencias(self.p), "donde-corre.md")


class TestParaEnviar(Base):
    def test_para_enviar_rechaza_marcadores_pendientes(self):
        with (self.p / "README.md").open("a", encoding="utf-8") as f:
            f.write("\nPENDIENTE-SOPORTE\n")
        self.assertEqual(validar(self.p), [])
        pr = validar(self.p, para_enviar=True)
        self.assertProblema(pr, "readme:")
        self.assertProblema(pr, "PENDIENTE-")

    def test_pendiente_en_otro_archivo(self):
        with (self.refs / "conceptos.md").open("a", encoding="utf-8") as f:
            f.write("\nPENDIENTE-X\n")
        self.assertProblema(validar(self.p, para_enviar=True), "PENDIENTE-")


class TestOido(unittest.TestCase):
    def test_fecha_hablada(self):
        self.assertEqual(fecha_hablada("2026-11-17", "es"), "17 de noviembre de 2026")
        self.assertEqual(fecha_hablada("2026-11-07", "en"), "November 7, 2026")
        self.assertEqual(fecha_hablada("2026-11-17", "zh"), "2026 年 11 月 17 日")
        with self.assertRaises(ValueError):
            fecha_hablada("2026-11-17", "fr")
        with self.assertRaises(ValueError):
            fecha_hablada("2026-13-45", "es")

    def test_oido_marca_ruta_con_mayor(self):
        self.assertIn("ruta con «>»", problemas_de_oido("abre «Tus plugins > Mostrar todo»", "x")[0])

    def test_oido_marca_mayor_de_ancho_completo(self):
        self.assertEqual(len(problemas_de_oido("打开“您的插件＞显示全部”", "x")), 1)

    def test_oido_no_marca_la_cita_de_markdown(self):
        self.assertEqual(problemas_de_oido("> Tus habilidades siguen ahí.", "x"), [])

    def test_oido_marca_fecha_iso_y_guion_u2011(self):
        self.assertEqual(len(problemas_de_oido("desde el 2026-11-30", "x")), 1)
        self.assertEqual(len(problemas_de_oido("2026\u201111\u201117", "x")), 1)

    def test_oido_marca_fecha_pegada_al_chino(self):
        self.assertEqual(len(problemas_de_oido("自2026-11-17起", "x")), 1)
        self.assertEqual(len(problemas_de_oido("生效于2026-11-17之后", "x")), 1)

    def test_oido_marca_fecha_abreviada(self):
        for texto, fecha in (("The Nov 30 date", "Nov 30"), ("The Nov. 30 date", "Nov. 30"),
                             ("desde el 30 nov. de 2026", "30 nov.")):
            with self.subTest(fecha):
                self.assertEqual(problemas_de_oido(texto, "x"),
                                 [f"x:1: fecha abreviada «{fecha}»"])

    def test_oido_no_marca_la_fecha_con_el_mes_en_palabras(self):
        for texto in ("November 30, 2026", "30 de noviembre"):
            with self.subTest(texto):
                self.assertEqual(problemas_de_oido(texto, "x"), [])

    def test_oido_respeta_consultada_y_vigente(self):
        self.assertEqual(problemas_de_oido(
            "Fuente (consultada 2026-11-17)\nVigente al: 2026-11-17", "x"), [])

    def test_oido_marca_flecha(self):
        self.assertIn("flecha", problemas_de_oido("«Personalizar» → «Plugins»", "x")[0])

    def test_oido_marca_url_suelta_y_perdona_enlace(self):
        self.assertIn("URL suelta", problemas_de_oido("ve a https://support.claude.com/es", "x")[0])
        self.assertEqual(problemas_de_oido("[ayuda oficial](https://support.claude.com/es)", "x"), [])

    def test_oido_ignora_codigo(self):
        self.assertEqual(problemas_de_oido(
            "usa `2026-11-17` y `A > B`\n```\nC > D 2026-01-01\n```", "x"), [])

    def test_oido_dice_el_renglon(self):
        self.assertTrue(problemas_de_oido("bien\nmal 2026-11-17", "x")[0].startswith("x:2:"))

    def test_oido_bitacora_solo_mira_la_prosa(self):
        t = ("## 2026-10-29 → 2026-11-09 · título\n- Aplica a: desde el 2026-11-12\n"
             "- Qué cambió: entra a «A > B»")
        self.assertEqual(len(problemas_oido_bitacora(t)), 1)


if __name__ == "__main__":
    unittest.main()

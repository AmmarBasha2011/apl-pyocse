"""مولّد تلقائياً — مكتبة pyocse لـ APL.

مكتبة pyocse للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pyocse، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYOCSE_FUNCS = {
    "بيوكس_اناليز_بروسيس": "pyocse.analyze.process",
    "بيوكس_اناليز_ديسبلي_موليكوليس": "pyocse.analyze.display_molecules",
    "بيوكس_اناليز_لمب_مول": "pyocse.analyze.lmp_mol",
    "بيوكس_اناليز_لمب_مول_بارس_دات": "pyocse.analyze.lmp_mol.parse_dat",
    "بيوكس_اناليز_لمب_مول_بارس_فرّغ": "pyocse.analyze.lmp_mol.parse_dump",
    "بيوكس_اناليز_لمب_مول_بلوت_روتاتيون": "pyocse.analyze.lmp_mol.plot_rotation",
    "بيوكس_اناليز_لمب_مول_جديد_فرّغ": "pyocse.analyze.lmp_mol.new_dump",
    "بيوكس_اناليز_لمب_مول_جلب_موليكول": "pyocse.analyze.lmp_mol.get_molecule",
    "بيوكس_اناليز_لمب_مول_جلب_موليكوليس": "pyocse.analyze.lmp_mol.get_molecules",
    "بيوكس_اناليز_لمب_مول_جلب_ورينتاتيون": "pyocse.analyze.lmp_mol.get_orientation",
    "بيوكس_اناليز_لمب_مول_جلب_ورينتاتيون_بيتوين": "pyocse.analyze.lmp_mol.get_orientation_between",
    "بيوكس_اناليز_لمب_مول_شو_موليكوليس": "pyocse.analyze.lmp_mol.show_molecules",
    "بيوكس_اناليز_لمب_مول_كومبوت_روتاتيونس": "pyocse.analyze.lmp_mol.compute_rotations",
    "بيوكس_اناليز_ين_قائمة": "pyocse.analyze.in_list",
    "بيوكس_وتيلس_اري_إلى_نص": "pyocse.utils.array_to_string",
    "بيوكس_وتيلس_اكورات_راوند": "pyocse.utils.accurate_round",
    "بيوكس_وتيلس_بروكرون": "pyocse.utils.procrun",
    "بيوكس_وتيلس_تيمبوراري_ديريكتوري": "pyocse.utils.temporary_directory",
    "بيوكس_وتيلس_تيمبوراري_ديريكتوري_تشانج": "pyocse.utils.temporary_directory_change",
    "بيوكس_وتيلس_تيمبوراري_كد": "pyocse.utils.temporary_cd",
    "بيوكس_وتيلس_جد_اوتليرس": "pyocse.utils.find_outliers",
    "بيوكس_وتيلس_جلب_لمب_يفس": "pyocse.utils.get_lmp_efs",
    "بيوكس_وتيلس_حمّل_تومل": "pyocse.utils.load_toml",
    "بيوكس_وتيلس_ريسيت_لامبس_سيل": "pyocse.utils.reset_lammps_cell",
    "بيوكس_وتيلس_فرّغ_تومل": "pyocse.utils.dump_toml",
    "بيوكس_وتيلس_قاموس_إلى_كسملستر": "pyocse.utils.dict_to_xmlstr",
    "بيوكس_وتيلس_كسمل_إلى_قاموس_قائمة": "pyocse.utils.xml_to_dict_list",
    "بيوكس_وتيلس_كومبوت_ر_2": "pyocse.utils.compute_r2",
    "بيوكس_وتيلس_مكدير_كد": "pyocse.utils.mkdir_cd",
    "بيوكس_وتيلس_نص_إلى_اري": "pyocse.utils.string_to_array",
    "بيوكس_وتيلس_وهيتش_لمب": "pyocse.utils.which_lmp",
    "بيوكس_ينتيرفاسيس_امبيرتولس_شغّل_انتيتشامبير": "pyocse.interfaces.ambertools.run_antechamber",
    "بيوكس_ينتيرفاسيس_ردكيت_RDKIT": "pyocse.interfaces.rdkit.RDKIT",
    "بيوكس_ينتيرفاسيس_ردكيت_RDKIT_إلى_اس": "pyocse.interfaces.rdkit.RDKIT.to_ase",
    "بيوكس_ينتيرفاسيس_ردكيت_RDKIT_إلى_بدب": "pyocse.interfaces.rdkit.RDKIT.to_pdb",
    "بيوكس_ينتيرفاسيس_ردكيت_RDKIT_إلى_بدبستر": "pyocse.interfaces.rdkit.RDKIT.to_pdbstr",
    "بيوكس_ينتيرفاسيس_ردكيت_RDKIT_إلى_سدف": "pyocse.interfaces.rdkit.RDKIT.to_sdf",
    "بيوكس_ينتيرفاسيس_ردكيت_RDKIT_إلى_ملف": "pyocse.interfaces.rdkit.RDKIT.to_file",
    "بيوكس_ينتيرفاسيس_ردكيت_RDKIT_جلب_سمارترس": "pyocse.interfaces.rdkit.RDKIT.get_smartrs",
    "بيوكس_ينتيرفاسيس_ردكيت_RDKIT_جلب_سميركس_مطابقات": "pyocse.interfaces.rdkit.RDKIT.get_smirks_matches",
    "بيوكس_ينتيرفاسيس_ردكيت_RDKIT_جلب_سميليس": "pyocse.interfaces.rdkit.RDKIT.get_smiles",
    "بيوكس_ينتيرفاسيس_ردكيت_RDKIT_جلب_نيتشارج_اند_سبين_مولتيبليسيتي": "pyocse.interfaces.rdkit.RDKIT.get_netcharge_and_spin_multiplicity",
    "بيوكس_ينتيرفاسيس_ردكيت_RDKIT_جلب_يليمينتس": "pyocse.interfaces.rdkit.RDKIT.get_elements",
    "بيوكس_ينتيرفاسيس_ردكيت_RDKIT_جينيرات_كونفورميرس": "pyocse.interfaces.rdkit.RDKIT.generate_conformers",
    "بيوكس_ينتيرفاسيس_ردكيت_RDKIT_سميليس_إلى_ردكيت_مول": "pyocse.interfaces.rdkit.RDKIT.smiles_to_rdkit_mol",
    "بيوكس_ينتيرفاسيس_ردكيت_RDKIT_ملف_إلى_ردكيت_مول": "pyocse.interfaces.rdkit.RDKIT.file_to_rdkit_mol",
    "بيوكس_ينتيرفاسيس_ردكيت_سميليس_إلى_اس_اند_بمج": "pyocse.interfaces.rdkit.smiles_to_ase_and_pmg",
}

PYOCSE_CONSTS = {
    "بيوكس_وتيلس_ROUND_05UP": "pyocse.utils.ROUND_05UP",
    "بيوكس_وتيلس_ROUND_HALF_EVEN": "pyocse.utils.ROUND_HALF_EVEN",
}

IMPORT_MODULES = ['pyocse', 'pyocse.analyze', 'pyocse.interfaces.ambertools', 'pyocse.interfaces.rdkit', 'pyocse.utils']
IMPORT_CHECK = r"(?<![\w.])(?:pyocse)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYOCSE_HELP = [
    "# pyocse - مكتبة pyocse للغة APL",
]

_PYOCSE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyocse_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYOCSE_CONSTS:
        return PYOCSE_CONSTS[word]
    if word in PYOCSE_FUNCS:
        return PYOCSE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYOCSE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYOCSE_TOKEN.sub(_pyocse_replace, text)

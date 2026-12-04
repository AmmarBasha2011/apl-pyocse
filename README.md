# مكتبة pyocse للغة APL

مكتبة pyocse للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pyocse`.

## التثبيت

```
عمار مكتبة تحميل pyocse
```

أو من داخل مشروعك:

```apl
استورد pyocse
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pyocse`، فلازم تكون متسطبة:

```
pip install pyocse
```

## الكلمات اللي بتضيفها

**49 عنصراً عربياً** (الدوال: 47، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيوكس_اناليز_بروسيس` | `pyocse.analyze.process` | دالة |
| `بيوكس_اناليز_ديسبلي_موليكوليس` | `pyocse.analyze.display_molecules` | دالة |
| `بيوكس_اناليز_لمب_مول` | `pyocse.analyze.lmp_mol` | دالة |
| `بيوكس_اناليز_لمب_مول_بارس_دات` | `pyocse.analyze.lmp_mol.parse_dat` | دالة |
| `بيوكس_اناليز_لمب_مول_بارس_فرّغ` | `pyocse.analyze.lmp_mol.parse_dump` | دالة |
| `بيوكس_اناليز_لمب_مول_بلوت_روتاتيون` | `pyocse.analyze.lmp_mol.plot_rotation` | دالة |
| `بيوكس_اناليز_لمب_مول_جديد_فرّغ` | `pyocse.analyze.lmp_mol.new_dump` | دالة |
| `بيوكس_اناليز_لمب_مول_جلب_موليكول` | `pyocse.analyze.lmp_mol.get_molecule` | دالة |
| `بيوكس_اناليز_لمب_مول_جلب_موليكوليس` | `pyocse.analyze.lmp_mol.get_molecules` | دالة |
| `بيوكس_اناليز_لمب_مول_جلب_ورينتاتيون` | `pyocse.analyze.lmp_mol.get_orientation` | دالة |
| `بيوكس_اناليز_لمب_مول_جلب_ورينتاتيون_بيتوين` | `pyocse.analyze.lmp_mol.get_orientation_between` | دالة |
| `بيوكس_اناليز_لمب_مول_شو_موليكوليس` | `pyocse.analyze.lmp_mol.show_molecules` | دالة |
| `بيوكس_اناليز_لمب_مول_كومبوت_روتاتيونس` | `pyocse.analyze.lmp_mol.compute_rotations` | دالة |
| `بيوكس_اناليز_ين_قائمة` | `pyocse.analyze.in_list` | دالة |
| `بيوكس_وتيلس_اري_إلى_نص` | `pyocse.utils.array_to_string` | دالة |
| `بيوكس_وتيلس_اكورات_راوند` | `pyocse.utils.accurate_round` | دالة |
| `بيوكس_وتيلس_بروكرون` | `pyocse.utils.procrun` | دالة |
| `بيوكس_وتيلس_تيمبوراري_ديريكتوري` | `pyocse.utils.temporary_directory` | دالة |
| `بيوكس_وتيلس_تيمبوراري_ديريكتوري_تشانج` | `pyocse.utils.temporary_directory_change` | دالة |
| `بيوكس_وتيلس_تيمبوراري_كد` | `pyocse.utils.temporary_cd` | دالة |
| `بيوكس_وتيلس_جد_اوتليرس` | `pyocse.utils.find_outliers` | دالة |
| `بيوكس_وتيلس_جلب_لمب_يفس` | `pyocse.utils.get_lmp_efs` | دالة |
| `بيوكس_وتيلس_حمّل_تومل` | `pyocse.utils.load_toml` | دالة |
| `بيوكس_وتيلس_ريسيت_لامبس_سيل` | `pyocse.utils.reset_lammps_cell` | دالة |
| `بيوكس_وتيلس_فرّغ_تومل` | `pyocse.utils.dump_toml` | دالة |
| `بيوكس_وتيلس_قاموس_إلى_كسملستر` | `pyocse.utils.dict_to_xmlstr` | دالة |
| `بيوكس_وتيلس_كسمل_إلى_قاموس_قائمة` | `pyocse.utils.xml_to_dict_list` | دالة |
| `بيوكس_وتيلس_كومبوت_ر_2` | `pyocse.utils.compute_r2` | دالة |
| `بيوكس_وتيلس_مكدير_كد` | `pyocse.utils.mkdir_cd` | دالة |
| `بيوكس_وتيلس_نص_إلى_اري` | `pyocse.utils.string_to_array` | دالة |
| `بيوكس_وتيلس_وهيتش_لمب` | `pyocse.utils.which_lmp` | دالة |
| `بيوكس_ينتيرفاسيس_امبيرتولس_شغّل_انتيتشامبير` | `pyocse.interfaces.ambertools.run_antechamber` | دالة |
| `بيوكس_ينتيرفاسيس_ردكيت_RDKIT` | `pyocse.interfaces.rdkit.RDKIT` | دالة |
| `بيوكس_ينتيرفاسيس_ردكيت_RDKIT_إلى_اس` | `pyocse.interfaces.rdkit.RDKIT.to_ase` | دالة |
| `بيوكس_ينتيرفاسيس_ردكيت_RDKIT_إلى_بدب` | `pyocse.interfaces.rdkit.RDKIT.to_pdb` | دالة |
| `بيوكس_ينتيرفاسيس_ردكيت_RDKIT_إلى_بدبستر` | `pyocse.interfaces.rdkit.RDKIT.to_pdbstr` | دالة |
| `بيوكس_ينتيرفاسيس_ردكيت_RDKIT_إلى_سدف` | `pyocse.interfaces.rdkit.RDKIT.to_sdf` | دالة |
| `بيوكس_ينتيرفاسيس_ردكيت_RDKIT_إلى_ملف` | `pyocse.interfaces.rdkit.RDKIT.to_file` | دالة |
| `بيوكس_ينتيرفاسيس_ردكيت_RDKIT_جلب_سمارترس` | `pyocse.interfaces.rdkit.RDKIT.get_smartrs` | دالة |
| `بيوكس_ينتيرفاسيس_ردكيت_RDKIT_جلب_سميركس_مطابقات` | `pyocse.interfaces.rdkit.RDKIT.get_smirks_matches` | دالة |
| `بيوكس_ينتيرفاسيس_ردكيت_RDKIT_جلب_سميليس` | `pyocse.interfaces.rdkit.RDKIT.get_smiles` | دالة |
| `بيوكس_ينتيرفاسيس_ردكيت_RDKIT_جلب_نيتشارج_اند_سبين_مولتيبليسيتي` | `pyocse.interfaces.rdkit.RDKIT.get_netcharge_and_spin_multiplicity` | دالة |
| `بيوكس_ينتيرفاسيس_ردكيت_RDKIT_جلب_يليمينتس` | `pyocse.interfaces.rdkit.RDKIT.get_elements` | دالة |
| `بيوكس_ينتيرفاسيس_ردكيت_RDKIT_جينيرات_كونفورميرس` | `pyocse.interfaces.rdkit.RDKIT.generate_conformers` | دالة |
| `بيوكس_ينتيرفاسيس_ردكيت_RDKIT_سميليس_إلى_ردكيت_مول` | `pyocse.interfaces.rdkit.RDKIT.smiles_to_rdkit_mol` | دالة |
| `بيوكس_ينتيرفاسيس_ردكيت_RDKIT_ملف_إلى_ردكيت_مول` | `pyocse.interfaces.rdkit.RDKIT.file_to_rdkit_mol` | دالة |
| `بيوكس_ينتيرفاسيس_ردكيت_سميليس_إلى_اس_اند_بمج` | `pyocse.interfaces.rdkit.smiles_to_ase_and_pmg` | دالة |
| `بيوكس_وتيلس_ROUND_05UP` | `pyocse.utils.ROUND_05UP` | ثابت |
| `بيوكس_وتيلس_ROUND_HALF_EVEN` | `pyocse.utils.ROUND_HALF_EVEN` | ثابت |

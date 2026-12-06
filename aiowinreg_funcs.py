"""مولّد تلقائياً — مكتبة aiowinreg لـ APL.

مكتبة aiowinreg للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية aiowinreg، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AIOWINREG_FUNCS = {
    "يوينريج_اهيف_AIO_وين_ريج_هيف": "aiowinreg.ahive.AIOWinRegHive",
    "يوينريج_اهيف_AIO_وين_ريج_هيف_أغلق": "aiowinreg.ahive.AIOWinRegHive.close",
    "يوينريج_اهيف_AIO_وين_ريج_هيف_جد_سوبكي": "aiowinreg.ahive.AIOWinRegHive.find_subkey",
    "يوينريج_اهيف_AIO_وين_ريج_هيف_جد_مفتاح": "aiowinreg.ahive.AIOWinRegHive.find_key",
    "يوينريج_اهيف_AIO_وين_ريج_هيف_جلب_سد": "aiowinreg.ahive.AIOWinRegHive.get_sd",
    "يوينريج_اهيف_AIO_وين_ريج_هيف_جلب_قيمة": "aiowinreg.ahive.AIOWinRegHive.get_value",
    "يوينريج_اهيف_AIO_وين_ريج_هيف_جلب_كلاس": "aiowinreg.ahive.AIOWinRegHive.get_class",
    "يوينريج_اهيف_AIO_وين_ريج_هيف_سيتوب": "aiowinreg.ahive.AIOWinRegHive.setup",
    "يوينريج_اهيف_AIO_وين_ريج_هيف_سيرتش": "aiowinreg.ahive.AIOWinRegHive.search",
    "يوينريج_اهيف_AIO_وين_ريج_هيف_سيرتش_روت_مفتاح": "aiowinreg.ahive.AIOWinRegHive.search_root_key",
    "يوينريج_اهيف_AIO_وين_ريج_هيف_فروم_بايتات": "aiowinreg.ahive.AIOWinRegHive.from_bytes",
    "يوينريج_اهيف_AIO_وين_ريج_هيف_فروم_بوفير": "aiowinreg.ahive.AIOWinRegHive.from_buffer",
    "يوينريج_اهيف_AIO_وين_ريج_هيف_فروم_ملف": "aiowinreg.ahive.AIOWinRegHive.from_file",
    "يوينريج_اهيف_AIO_وين_ريج_هيف_قائمة_قيم": "aiowinreg.ahive.AIOWinRegHive.list_values",
    "يوينريج_اهيف_AIO_وين_ريج_هيف_والك": "aiowinreg.ahive.AIOWinRegHive.walk",
    "يوينريج_اهيف_AIO_وين_ريج_هيف_ينوم_مفتاح": "aiowinreg.ahive.AIOWinRegHive.enum_key",
    "يوينريج_فيليستروكت_ري_NT_ريجيستري_RI": "aiowinreg.filestruct.ri.NTRegistryRI",
    "يوينريج_فيليستروكت_ري_NT_ريجيستري_RI_فروم_بايتات": "aiowinreg.filestruct.ri.NTRegistryRI.from_bytes",
    "يوينريج_فيليستروكت_ري_NT_ريجيستري_RI_فروم_بوفير": "aiowinreg.filestruct.ri.NTRegistryRI.from_buffer",
    "يوينريج_فيليستروكت_ريجسيل_NT_ريجيستري_سيل": "aiowinreg.filestruct.regcell.NTRegistryCell",
    "يوينريج_فيليستروكت_ريجسيل_NT_ريجيستري_سيل_اريد": "aiowinreg.filestruct.regcell.NTRegistryCell.aread",
    "يوينريج_فيليستروكت_ريجسيل_NT_ريجيستري_سيل_اقرأ": "aiowinreg.filestruct.regcell.NTRegistryCell.read",
    "يوينريج_فيليستروكت_ريجسيل_NT_ريجيستري_سيل_الود_بيانات_فروم_وفسيت": "aiowinreg.filestruct.regcell.NTRegistryCell.aload_data_from_offset",
    "يوينريج_فيليستروكت_ريجسيل_NT_ريجيستري_سيل_حمّل_بيانات_فروم_وفسيت": "aiowinreg.filestruct.regcell.NTRegistryCell.load_data_from_offset",
    "يوينريج_فيليستروكت_سك_NT_ريجيستري_SK": "aiowinreg.filestruct.sk.NTRegistrySK",
    "يوينريج_فيليستروكت_سك_NT_ريجيستري_SK_فروم_بايتات": "aiowinreg.filestruct.sk.NTRegistrySK.from_bytes",
    "يوينريج_فيليستروكت_سك_NT_ريجيستري_SK_فروم_بوفير": "aiowinreg.filestruct.sk.NTRegistrySK.from_buffer",
    "يوينريج_فيليستروكت_فالويليست_قيمة_قائمة": "aiowinreg.filestruct.valuelist.ValueList",
    "يوينريج_فيليستروكت_فالويليست_قيمة_قائمة_الود_بيانات_فروم_وفسيت": "aiowinreg.filestruct.valuelist.ValueList.aload_data_from_offset",
    "يوينريج_فيليستروكت_فالويليست_قيمة_قائمة_حمّل_بيانات_فروم_وفسيت": "aiowinreg.filestruct.valuelist.ValueList.load_data_from_offset",
    "يوينريج_فيليستروكت_فالويليست_قيمة_قائمة_فروم_بايتات": "aiowinreg.filestruct.valuelist.ValueList.from_bytes",
    "يوينريج_فيليستروكت_فالويليست_قيمة_قائمة_فروم_بوفير": "aiowinreg.filestruct.valuelist.ValueList.from_buffer",
    "يوينريج_فيليستروكت_فك_NT_ريجيستري_VK": "aiowinreg.filestruct.vk.NTRegistryVK",
    "يوينريج_فيليستروكت_فك_NT_ريجيستري_VK_الود_بيانات": "aiowinreg.filestruct.vk.NTRegistryVK.aload_data",
    "يوينريج_فيليستروكت_فك_NT_ريجيستري_VK_حمّل_بيانات": "aiowinreg.filestruct.vk.NTRegistryVK.load_data",
    "يوينريج_فيليستروكت_فك_NT_ريجيستري_VK_فروم_بايتات": "aiowinreg.filestruct.vk.NTRegistryVK.from_bytes",
    "يوينريج_فيليستروكت_فك_NT_ريجيستري_VK_فروم_بوفير": "aiowinreg.filestruct.vk.NTRegistryVK.from_buffer",
    "يوينريج_فيليستروكت_فك_NT_ريجيستري_VK_فورمات_بيانات": "aiowinreg.filestruct.vk.NTRegistryVK.format_data",
    "يوينريج_فيليستروكت_فك_ريجتيب": "aiowinreg.filestruct.vk.REGTYPE",
    "يوينريج_فيليستروكت_لف_NT_ريجيستري_LF": "aiowinreg.filestruct.lf.NTRegistryLF",
    "يوينريج_فيليستروكت_لف_NT_ريجيستري_LF_جلب_مفتاح_وفسيتس": "aiowinreg.filestruct.lf.NTRegistryLF.get_key_offsets",
    "يوينريج_فيليستروكت_لف_NT_ريجيستري_LF_فروم_بايتات": "aiowinreg.filestruct.lf.NTRegistryLF.from_bytes",
    "يوينريج_فيليستروكت_لف_NT_ريجيستري_LF_فروم_بوفير": "aiowinreg.filestruct.lf.NTRegistryLF.from_buffer",
    "يوينريج_فيليستروكت_له_NT_ريجيستري_LH": "aiowinreg.filestruct.lh.NTRegistryLH",
    "يوينريج_فيليستروكت_له_NT_ريجيستري_LH_جلب_مفتاح_وفسيتس": "aiowinreg.filestruct.lh.NTRegistryLH.get_key_offsets",
    "يوينريج_فيليستروكت_له_NT_ريجيستري_LH_فروم_بايتات": "aiowinreg.filestruct.lh.NTRegistryLH.from_bytes",
    "يوينريج_فيليستروكت_له_NT_ريجيستري_LH_فروم_بوفير": "aiowinreg.filestruct.lh.NTRegistryLH.from_buffer",
    "يوينريج_فيليستروكت_له_NT_ريجيستري_LH_كالك_هاش": "aiowinreg.filestruct.lh.NTRegistryLH.calc_hash",
    "يوينريج_فيليستروكت_نك_NK_علم": "aiowinreg.filestruct.nk.NKFlag",
    "يوينريج_فيليستروكت_نك_NT_ريجيستري_NK": "aiowinreg.filestruct.nk.NTRegistryNK",
    "يوينريج_فيليستروكت_نك_NT_ريجيستري_NK_فروم_بايتات": "aiowinreg.filestruct.nk.NTRegistryNK.from_bytes",
    "يوينريج_فيليستروكت_نك_NT_ريجيستري_NK_فروم_بوفير": "aiowinreg.filestruct.nk.NTRegistryNK.from_buffer",
    "يوينريج_فيليستروكت_نك_NT_ريجيستري_NK_ناميبارس": "aiowinreg.filestruct.nk.NTRegistryNK.nameparse",
    "يوينريج_فيليستروكت_هاشريكورد_NT_ريجيستري_HR": "aiowinreg.filestruct.hashrecord.NTRegistryHR",
    "يوينريج_فيليستروكت_هاشريكورد_NT_ريجيستري_HR_فروم_بايتات": "aiowinreg.filestruct.hashrecord.NTRegistryHR.from_bytes",
    "يوينريج_فيليستروكت_هاشريكورد_NT_ريجيستري_HR_فروم_بوفير": "aiowinreg.filestruct.hashrecord.NTRegistryHR.from_buffer",
    "يوينريج_فيليستروكت_هبين_NT_ريجيستري_هبين": "aiowinreg.filestruct.hbin.NTRegistryHbin",
    "يوينريج_فيليستروكت_هبين_NT_ريجيستري_هبين_اريد": "aiowinreg.filestruct.hbin.NTRegistryHbin.aread",
    "يوينريج_فيليستروكت_هبين_NT_ريجيستري_هبين_اقرأ": "aiowinreg.filestruct.hbin.NTRegistryHbin.read",
    "يوينريج_فيليستروكت_هبين_NT_ريجيستري_هبين_بارس_هيدير_بايتات": "aiowinreg.filestruct.hbin.NTRegistryHbin.parse_header_bytes",
    "يوينريج_فيليستروكت_هبين_NT_ريجيستري_هبين_بارس_هيدير_بوفير": "aiowinreg.filestruct.hbin.NTRegistryHbin.parse_header_buffer",
    "يوينريج_فيليستروكت_هيدير_NT_ريجيستري_هيدر": "aiowinreg.filestruct.header.NTRegistryHeadr",
    "يوينريج_فيليستروكت_هيدير_NT_ريجيستري_هيدر_اريد": "aiowinreg.filestruct.header.NTRegistryHeadr.aread",
    "يوينريج_فيليستروكت_هيدير_NT_ريجيستري_هيدر_اقرأ": "aiowinreg.filestruct.header.NTRegistryHeadr.read",
    "يوينريج_فيليستروكت_هيدير_NT_ريجيستري_هيدر_بارس_هيدير_بايتات": "aiowinreg.filestruct.header.NTRegistryHeadr.parse_header_bytes",
    "يوينريج_فيليستروكت_هيدير_NT_ريجيستري_هيدر_بارس_هيدير_بوفير": "aiowinreg.filestruct.header.NTRegistryHeadr.parse_header_buffer",
    "يوينريج_هيف_AIO_وين_ريج_هيف": "aiowinreg.hive.AIOWinRegHive",
    "يوينريج_هيف_AIO_وين_ريج_هيف_أغلق": "aiowinreg.hive.AIOWinRegHive.close",
    "يوينريج_هيف_AIO_وين_ريج_هيف_جد_سوبكي": "aiowinreg.hive.AIOWinRegHive.find_subkey",
    "يوينريج_هيف_AIO_وين_ريج_هيف_جد_مفتاح": "aiowinreg.hive.AIOWinRegHive.find_key",
    "يوينريج_هيف_AIO_وين_ريج_هيف_جلب_سد": "aiowinreg.hive.AIOWinRegHive.get_sd",
    "يوينريج_هيف_AIO_وين_ريج_هيف_جلب_قيمة": "aiowinreg.hive.AIOWinRegHive.get_value",
    "يوينريج_هيف_AIO_وين_ريج_هيف_جلب_كلاس": "aiowinreg.hive.AIOWinRegHive.get_class",
    "يوينريج_هيف_AIO_وين_ريج_هيف_سيتوب": "aiowinreg.hive.AIOWinRegHive.setup",
    "يوينريج_هيف_AIO_وين_ريج_هيف_سيرتش": "aiowinreg.hive.AIOWinRegHive.search",
    "يوينريج_هيف_AIO_وين_ريج_هيف_سيرتش_روت_مفتاح": "aiowinreg.hive.AIOWinRegHive.search_root_key",
    "يوينريج_هيف_AIO_وين_ريج_هيف_فروم_بايتات": "aiowinreg.hive.AIOWinRegHive.from_bytes",
    "يوينريج_هيف_AIO_وين_ريج_هيف_فروم_بوفير": "aiowinreg.hive.AIOWinRegHive.from_buffer",
    "يوينريج_هيف_AIO_وين_ريج_هيف_فروم_ملف": "aiowinreg.hive.AIOWinRegHive.from_file",
    "يوينريج_هيف_AIO_وين_ريج_هيف_قائمة_قيم": "aiowinreg.hive.AIOWinRegHive.list_values",
    "يوينريج_هيف_AIO_وين_ريج_هيف_والك": "aiowinreg.hive.AIOWinRegHive.walk",
    "يوينريج_هيف_AIO_وين_ريج_هيف_ينوم_مفتاح": "aiowinreg.hive.AIOWinRegHive.enum_key",
    "يوينريج_وتيلس_افيل_A_بوفير": "aiowinreg.utils.afile.ABuffer",
    "يوينريج_وتيلس_افيل_A_بوفير_أغلق": "aiowinreg.utils.afile.ABuffer.close",
    "يوينريج_وتيلس_افيل_A_بوفير_ابحث": "aiowinreg.utils.afile.ABuffer.seek",
    "يوينريج_وتيلس_افيل_A_بوفير_اقرأ": "aiowinreg.utils.afile.ABuffer.read",
    "يوينريج_وتيلس_افيل_A_ملف": "aiowinreg.utils.afile.AFile",
    "يوينريج_وتيلس_افيل_A_ملف_أغلق": "aiowinreg.utils.afile.AFile.close",
    "يوينريج_وتيلس_افيل_A_ملف_ابحث": "aiowinreg.utils.afile.AFile.seek",
    "يوينريج_وتيلس_افيل_A_ملف_اقرأ": "aiowinreg.utils.afile.AFile.read",
    "يوينريج_وتيلس_ريجكمدباثكومبليتير_ريجكمد_مسار_كومبليتير": "aiowinreg.utils.regcmdpathcompleter.REGCMDPathCompleter",
    "يوينريج_وتيلس_ريجكمدباثكومبليتير_ريجكمد_مسار_كومبليتير_جلب_كومبليتيونس": "aiowinreg.utils.regcmdpathcompleter.REGCMDPathCompleter.get_completions",
    "يوينريج_يكسامبليس_كونسول_وين_ريج_ريدير_كونسول": "aiowinreg.examples.console.WinRegReaderConsole",
    "يوينريج_يكسامبليس_كونسول_وين_ريج_ريدير_كونسول_جلب_كورينت_فالس": "aiowinreg.examples.console.WinRegReaderConsole.get_current_vals",
    "يوينريج_يكسامبليس_كونسول_وين_ريج_ريدير_كونسول_جلب_كورينت_مفاتيح": "aiowinreg.examples.console.WinRegReaderConsole.get_current_keys",
    "يوينريج_يكسامبليس_كونسول_وين_ريج_ريدير_كونسول_دو_افتح": "aiowinreg.examples.console.WinRegReaderConsole.do_open",
    "يوينريج_يكسامبليس_كونسول_وين_ريج_ريدير_كونسول_دو_سد": "aiowinreg.examples.console.WinRegReaderConsole.do_sd",
    "يوينريج_يكسامبليس_كونسول_وين_ريج_ريدير_كونسول_دو_كات": "aiowinreg.examples.console.WinRegReaderConsole.do_cat",
    "يوينريج_يكسامبليس_كونسول_وين_ريج_ريدير_كونسول_دو_كد": "aiowinreg.examples.console.WinRegReaderConsole.do_cd",
    "يوينريج_يكسامبليس_كونسول_وين_ريج_ريدير_كونسول_دو_كلاس": "aiowinreg.examples.console.WinRegReaderConsole.do_class",
    "يوينريج_يكسامبليس_كونسول_وين_ريج_ريدير_كونسول_دو_لس": "aiowinreg.examples.console.WinRegReaderConsole.do_ls",
    "يوينريج_يكسامبليس_كونسول_وين_ريج_ريدير_كونسول_دو_لسفال": "aiowinreg.examples.console.WinRegReaderConsole.do_lsval",
    "يوينريج_يكسامبليس_كونسول_وين_ريج_ريدير_كونسول_دو_والك": "aiowinreg.examples.console.WinRegReaderConsole.do_walk",
    "يوينريج_يكستيرنال_يوكمد_يوكمد_نيستيد_كومبليتير_نيستيد_كومبليتير": "aiowinreg.external.aiocmd.aiocmd.nested_completer.NestedCompleter",
    "يوينريج_يكستيرنال_يوكمد_يوكمد_نيستيد_كومبليتير_نيستيد_كومبليتير_جلب_كومبليتيونس": "aiowinreg.external.aiocmd.aiocmd.nested_completer.NestedCompleter.get_completions",
    "يوينريج_يكستيرنال_يوكمد_يوكمد_نيستيد_كومبليتير_نيستيد_كومبليتير_فروم_نيستيد_قاموس": "aiowinreg.external.aiocmd.aiocmd.nested_completer.NestedCompleter.from_nested_dict",
    "يوينريج_يكستيرنال_يوكمد_يوكمد_يوكمد_برومبت_تولكيت_كمد": "aiowinreg.external.aiocmd.aiocmd.aiocmd.PromptToolkitCmd",
    "يوينريج_يكستيرنال_يوكمد_يوكمد_يوكمد_برومبت_تولكيت_كمد_دو_كويت": "aiowinreg.external.aiocmd.aiocmd.aiocmd.PromptToolkitCmd.do_quit",
    "يوينريج_يكستيرنال_يوكمد_يوكمد_يوكمد_برومبت_تولكيت_كمد_دو_هيلب": "aiowinreg.external.aiocmd.aiocmd.aiocmd.PromptToolkitCmd.do_help",
    "يوينريج_يكستيرنال_يوكمد_يوكمد_يوكمد_برومبت_تولكيت_كمد_شغّل": "aiowinreg.external.aiocmd.aiocmd.aiocmd.PromptToolkitCmd.run",
    "يوينريج_يكستيرنال_يوكمد_يوكمد_يوكمد_يكسيت_برومبت_استثناء": "aiowinreg.external.aiocmd.aiocmd.aiocmd.ExitPromptException",
}

AIOWINREG_CONSTS = {
    "يوينريج_فيليستروكت_نك_NK_علم_ASCII_NAME": "aiowinreg.filestruct.nk.NKFlag.ASCII_NAME",
    "يوينريج_فيليستروكت_نك_NK_علم_NO_احذف": "aiowinreg.filestruct.nk.NKFlag.NO_DELETE",
    "يوينريج_فيليستروكت_نك_NK_علم_ROOT": "aiowinreg.filestruct.nk.NKFlag.ROOT",
    "يوينريج_فيليستروكت_نك_NK_علم_UNK1": "aiowinreg.filestruct.nk.NKFlag.UNK1",
    "يوينريج_فيليستروكت_نك_NK_علم_UNK2": "aiowinreg.filestruct.nk.NKFlag.UNK2",
    "يوينريج_فيليستروكت_نك_NK_علم_UNK3": "aiowinreg.filestruct.nk.NKFlag.UNK3",
    "يوينريج_فيليستروكت_نك_NK_علم_بريديفينيد_هاندل": "aiowinreg.filestruct.nk.NKFlag.PREDEFINED_HANDLE",
    "يوينريج_فيليستروكت_نك_NK_علم_سيملينك": "aiowinreg.filestruct.nk.NKFlag.SYMLINK",
    "يوينريج_فيليستروكت_نك_NK_علم_فوريجن_MOUNT": "aiowinreg.filestruct.nk.NKFlag.FOREIGN_MOUNT",
    "يوينريج_فيليستروكت_نك_NK_علم_فولاتيل": "aiowinreg.filestruct.nk.NKFlag.VOLATILE",
    "يوينريج_يكستيرنال_يوكمد_يوكمد_يوكمد_برومبت_تولكيت_كمد_ATTR_START": "aiowinreg.external.aiocmd.aiocmd.aiocmd.PromptToolkitCmd.ATTR_START",
}

IMPORT_MODULES = ['aiowinreg', 'aiowinreg.ahive', 'aiowinreg.examples.console', 'aiowinreg.external.aiocmd.aiocmd.aiocmd', 'aiowinreg.external.aiocmd.aiocmd.nested_completer', 'aiowinreg.filestruct.hashrecord', 'aiowinreg.filestruct.hbin', 'aiowinreg.filestruct.header', 'aiowinreg.filestruct.lf', 'aiowinreg.filestruct.lh', 'aiowinreg.filestruct.nk', 'aiowinreg.filestruct.regcell', 'aiowinreg.filestruct.ri', 'aiowinreg.filestruct.sk', 'aiowinreg.filestruct.valuelist', 'aiowinreg.filestruct.vk', 'aiowinreg.hive', 'aiowinreg.utils.afile', 'aiowinreg.utils.regcmdpathcompleter']
IMPORT_CHECK = r"(?<![\w.])(?:aiowinreg)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AIOWINREG_HELP = [
    "# aiowinreg - مكتبة aiowinreg للغة APL",
]

_AIOWINREG_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _aiowinreg_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AIOWINREG_CONSTS:
        return AIOWINREG_CONSTS[word]
    if word in AIOWINREG_FUNCS:
        return AIOWINREG_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AIOWINREG_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AIOWINREG_TOKEN.sub(_aiowinreg_replace, text)

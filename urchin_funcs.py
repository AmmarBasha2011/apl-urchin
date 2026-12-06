"""مولّد تلقائياً — مكتبة urchin لـ APL.

مكتبة urchin للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية urchin، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

URCHIN_FUNCS = {
    "ورتشين_أساس_URDF_نوع": "urchin.base.URDFType",
    "ورتشين_أساس_URDF_نوع_ويث_ميش": "urchin.base.URDFTypeWithMesh",
    "ورتشين_ترانسميسيون_اكتواتور": "urchin.transmission.Actuator",
    "ورتشين_ترانسميسيون_اكتواتور_انسخ": "urchin.transmission.Actuator.copy",
    "ورتشين_ترانسميسيون_ترانسميسيون": "urchin.transmission.Transmission",
    "ورتشين_ترانسميسيون_ترانسميسيون_انسخ": "urchin.transmission.Transmission.copy",
    "ورتشين_ترانسميسيون_ترانسميسيون_جوينت": "urchin.transmission.TransmissionJoint",
    "ورتشين_ترانسميسيون_ترانسميسيون_جوينت_انسخ": "urchin.transmission.TransmissionJoint.copy",
    "ورتشين_جوينت_جوينت": "urchin.joint.Joint",
    "ورتشين_جوينت_جوينت_انسخ": "urchin.joint.Joint.copy",
    "ورتشين_جوينت_جوينت_جلب_تشيلد_بوس": "urchin.joint.Joint.get_child_pose",
    "ورتشين_جوينت_جوينت_جلب_تشيلد_بوسيس": "urchin.joint.Joint.get_child_poses",
    "ورتشين_جوينت_جوينت_حد": "urchin.joint.JointLimit",
    "ورتشين_جوينت_جوينت_حد_انسخ": "urchin.joint.JointLimit.copy",
    "ورتشين_جوينت_جوينت_ديناميكس": "urchin.joint.JointDynamics",
    "ورتشين_جوينت_جوينت_ديناميكس_انسخ": "urchin.joint.JointDynamics.copy",
    "ورتشين_جوينت_جوينت_كاليبراتيون": "urchin.joint.JointCalibration",
    "ورتشين_جوينت_جوينت_كاليبراتيون_انسخ": "urchin.joint.JointCalibration.copy",
    "ورتشين_جوينت_جوينت_ميميك": "urchin.joint.JointMimic",
    "ورتشين_جوينت_جوينت_ميميك_انسخ": "urchin.joint.JointMimic.copy",
    "ورتشين_جوينت_جوينت_هل_فاليد": "urchin.joint.Joint.is_valid",
    "ورتشين_جوينت_سافيتي_كونترولير": "urchin.joint.SafetyController",
    "ورتشين_جوينت_سافيتي_كونترولير_انسخ": "urchin.joint.SafetyController.copy",
    "ورتشين_لينك_بوكس": "urchin.link.Box",
    "ورتشين_لينك_بوكس_انسخ": "urchin.link.Box.copy",
    "ورتشين_لينك_جيوميتري": "urchin.link.Geometry",
    "ورتشين_لينك_جيوميتري_انسخ": "urchin.link.Geometry.copy",
    "ورتشين_لينك_سفير": "urchin.link.Sphere",
    "ورتشين_لينك_سفير_انسخ": "urchin.link.Sphere.copy",
    "ورتشين_لينك_سيليندير": "urchin.link.Cylinder",
    "ورتشين_لينك_سيليندير_انسخ": "urchin.link.Cylinder.copy",
    "ورتشين_لينك_فيسوال": "urchin.link.Visual",
    "ورتشين_لينك_فيسوال_انسخ": "urchin.link.Visual.copy",
    "ورتشين_لينك_كوليسيون": "urchin.link.Collision",
    "ورتشين_لينك_كوليسيون_انسخ": "urchin.link.Collision.copy",
    "ورتشين_لينك_لينك": "urchin.link.Link",
    "ورتشين_لينك_لينك_انسخ": "urchin.link.Link.copy",
    "ورتشين_لينك_ميش": "urchin.link.Mesh",
    "ورتشين_لينك_ميش_انسخ": "urchin.link.Mesh.copy",
    "ورتشين_لينك_ينيرتيال": "urchin.link.Inertial",
    "ورتشين_لينك_ينيرتيال_انسخ": "urchin.link.Inertial.copy",
    "ورتشين_ماتيريال_تيكستور": "urchin.material.Texture",
    "ورتشين_ماتيريال_تيكستور_انسخ": "urchin.material.Texture.copy",
    "ورتشين_ماتيريال_ماتيريال": "urchin.material.Material",
    "ورتشين_ماتيريال_ماتيريال_انسخ": "urchin.material.Material.copy",
    "ورتشين_وتيلس_بارس_وريجين": "urchin.utils.parse_origin",
    "ورتشين_وتيلس_جلب_فيلينام": "urchin.utils.get_filename",
    "ورتشين_وتيلس_حمّل_ميشيس": "urchin.utils.load_meshes",
    "ورتشين_وتيلس_ربي_إلى_ماتريكس": "urchin.utils.rpy_to_matrix",
    "ورتشين_وتيلس_ريسولف_باكاج_وري": "urchin.utils.resolve_package_uri",
    "ورتشين_وتيلس_كسيز_ربي_إلى_ماتريكس": "urchin.utils.xyz_rpy_to_matrix",
    "ورتشين_وتيلس_كونفيجور_وريجين": "urchin.utils.configure_origin",
    "ورتشين_وتيلس_ماتريكس_إلى_ربي": "urchin.utils.matrix_to_rpy",
    "ورتشين_وتيلس_ماتريكس_إلى_كسيز_ربي": "urchin.utils.matrix_to_xyz_rpy",
    "ورتشين_وتيلس_ونبارس_وريجين": "urchin.utils.unparse_origin",
    "ورتشين_وردف_URDF": "urchin.urdf.URDF",
    "ورتشين_وردف_URDF_اربط": "urchin.urdf.URDF.join",
    "ورتشين_وردف_URDF_انسخ": "urchin.urdf.URDF.copy",
    "ورتشين_وردف_URDF_انيمات": "urchin.urdf.URDF.animate",
    "ورتشين_وردف_URDF_حمّل": "urchin.urdf.URDF.load",
    "ورتشين_وردف_URDF_ساف": "urchin.urdf.URDF.save",
    "ورتشين_وردف_URDF_شو": "urchin.urdf.URDF.show",
    "ورتشين_وردف_URDF_فيسوال_تريميش_فك": "urchin.urdf.URDF.visual_trimesh_fk",
    "ورتشين_وردف_URDF_فيسوال_تريميش_فك_باتش": "urchin.urdf.URDF.visual_trimesh_fk_batch",
    "ورتشين_وردف_URDF_فيسوال_جيوميتري_فك": "urchin.urdf.URDF.visual_geometry_fk",
    "ورتشين_وردف_URDF_فيسوال_جيوميتري_فك_باتش": "urchin.urdf.URDF.visual_geometry_fk_batch",
    "ورتشين_وردف_URDF_كفج_إلى_فيكتور": "urchin.urdf.URDF.cfg_to_vector",
    "ورتشين_وردف_URDF_كوليسيون_تريميش_فك": "urchin.urdf.URDF.collision_trimesh_fk",
    "ورتشين_وردف_URDF_كوليسيون_تريميش_فك_باتش": "urchin.urdf.URDF.collision_trimesh_fk_batch",
    "ورتشين_وردف_URDF_كوليسيون_جيوميتري_فك": "urchin.urdf.URDF.collision_geometry_fk",
    "ورتشين_وردف_URDF_كوليسيون_جيوميتري_فك_باتش": "urchin.urdf.URDF.collision_geometry_fk_batch",
    "ورتشين_وردف_URDF_لينك_فك": "urchin.urdf.URDF.link_fk",
    "ورتشين_وردف_URDF_لينك_فك_باتش": "urchin.urdf.URDF.link_fk_batch",
}

URCHIN_CONSTS = {
}

IMPORT_MODULES = ['urchin', 'urchin.base', 'urchin.joint', 'urchin.link', 'urchin.material', 'urchin.transmission', 'urchin.urdf', 'urchin.utils']
IMPORT_CHECK = r"(?<![\w.])(?:urchin)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

URCHIN_HELP = [
    "# urchin - مكتبة urchin للغة APL",
]

_URCHIN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _urchin_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in URCHIN_CONSTS:
        return URCHIN_CONSTS[word]
    if word in URCHIN_FUNCS:
        return URCHIN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def URCHIN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _URCHIN_TOKEN.sub(_urchin_replace, text)

Last updated: 2026-12-06

# مكتبة urchin للغة APL

مكتبة urchin للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `urchin`.

## التثبيت

```
عمار مكتبة تحميل urchin
```

أو من داخل مشروعك:

```apl
استورد urchin
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `urchin`، فلازم تكون متسطبة:

```
pip install urchin
```

## الكلمات اللي بتضيفها

**73 عنصراً عربياً** (الدوال: 73، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ورتشين_أساس_URDF_نوع` | `urchin.base.URDFType` | دالة |
| `ورتشين_أساس_URDF_نوع_ويث_ميش` | `urchin.base.URDFTypeWithMesh` | دالة |
| `ورتشين_ترانسميسيون_اكتواتور` | `urchin.transmission.Actuator` | دالة |
| `ورتشين_ترانسميسيون_اكتواتور_انسخ` | `urchin.transmission.Actuator.copy` | دالة |
| `ورتشين_ترانسميسيون_ترانسميسيون` | `urchin.transmission.Transmission` | دالة |
| `ورتشين_ترانسميسيون_ترانسميسيون_انسخ` | `urchin.transmission.Transmission.copy` | دالة |
| `ورتشين_ترانسميسيون_ترانسميسيون_جوينت` | `urchin.transmission.TransmissionJoint` | دالة |
| `ورتشين_ترانسميسيون_ترانسميسيون_جوينت_انسخ` | `urchin.transmission.TransmissionJoint.copy` | دالة |
| `ورتشين_جوينت_جوينت` | `urchin.joint.Joint` | دالة |
| `ورتشين_جوينت_جوينت_انسخ` | `urchin.joint.Joint.copy` | دالة |
| `ورتشين_جوينت_جوينت_جلب_تشيلد_بوس` | `urchin.joint.Joint.get_child_pose` | دالة |
| `ورتشين_جوينت_جوينت_جلب_تشيلد_بوسيس` | `urchin.joint.Joint.get_child_poses` | دالة |
| `ورتشين_جوينت_جوينت_حد` | `urchin.joint.JointLimit` | دالة |
| `ورتشين_جوينت_جوينت_حد_انسخ` | `urchin.joint.JointLimit.copy` | دالة |
| `ورتشين_جوينت_جوينت_ديناميكس` | `urchin.joint.JointDynamics` | دالة |
| `ورتشين_جوينت_جوينت_ديناميكس_انسخ` | `urchin.joint.JointDynamics.copy` | دالة |
| `ورتشين_جوينت_جوينت_كاليبراتيون` | `urchin.joint.JointCalibration` | دالة |
| `ورتشين_جوينت_جوينت_كاليبراتيون_انسخ` | `urchin.joint.JointCalibration.copy` | دالة |
| `ورتشين_جوينت_جوينت_ميميك` | `urchin.joint.JointMimic` | دالة |
| `ورتشين_جوينت_جوينت_ميميك_انسخ` | `urchin.joint.JointMimic.copy` | دالة |
| `ورتشين_جوينت_جوينت_هل_فاليد` | `urchin.joint.Joint.is_valid` | دالة |
| `ورتشين_جوينت_سافيتي_كونترولير` | `urchin.joint.SafetyController` | دالة |
| `ورتشين_جوينت_سافيتي_كونترولير_انسخ` | `urchin.joint.SafetyController.copy` | دالة |
| `ورتشين_لينك_بوكس` | `urchin.link.Box` | دالة |
| `ورتشين_لينك_بوكس_انسخ` | `urchin.link.Box.copy` | دالة |
| `ورتشين_لينك_جيوميتري` | `urchin.link.Geometry` | دالة |
| `ورتشين_لينك_جيوميتري_انسخ` | `urchin.link.Geometry.copy` | دالة |
| `ورتشين_لينك_سفير` | `urchin.link.Sphere` | دالة |
| `ورتشين_لينك_سفير_انسخ` | `urchin.link.Sphere.copy` | دالة |
| `ورتشين_لينك_سيليندير` | `urchin.link.Cylinder` | دالة |
| `ورتشين_لينك_سيليندير_انسخ` | `urchin.link.Cylinder.copy` | دالة |
| `ورتشين_لينك_فيسوال` | `urchin.link.Visual` | دالة |
| `ورتشين_لينك_فيسوال_انسخ` | `urchin.link.Visual.copy` | دالة |
| `ورتشين_لينك_كوليسيون` | `urchin.link.Collision` | دالة |
| `ورتشين_لينك_كوليسيون_انسخ` | `urchin.link.Collision.copy` | دالة |
| `ورتشين_لينك_لينك` | `urchin.link.Link` | دالة |
| `ورتشين_لينك_لينك_انسخ` | `urchin.link.Link.copy` | دالة |
| `ورتشين_لينك_ميش` | `urchin.link.Mesh` | دالة |
| `ورتشين_لينك_ميش_انسخ` | `urchin.link.Mesh.copy` | دالة |
| `ورتشين_لينك_ينيرتيال` | `urchin.link.Inertial` | دالة |
| `ورتشين_لينك_ينيرتيال_انسخ` | `urchin.link.Inertial.copy` | دالة |
| `ورتشين_ماتيريال_تيكستور` | `urchin.material.Texture` | دالة |
| `ورتشين_ماتيريال_تيكستور_انسخ` | `urchin.material.Texture.copy` | دالة |
| `ورتشين_ماتيريال_ماتيريال` | `urchin.material.Material` | دالة |
| `ورتشين_ماتيريال_ماتيريال_انسخ` | `urchin.material.Material.copy` | دالة |
| `ورتشين_وتيلس_بارس_وريجين` | `urchin.utils.parse_origin` | دالة |
| `ورتشين_وتيلس_جلب_فيلينام` | `urchin.utils.get_filename` | دالة |
| `ورتشين_وتيلس_حمّل_ميشيس` | `urchin.utils.load_meshes` | دالة |
| `ورتشين_وتيلس_ربي_إلى_ماتريكس` | `urchin.utils.rpy_to_matrix` | دالة |
| `ورتشين_وتيلس_ريسولف_باكاج_وري` | `urchin.utils.resolve_package_uri` | دالة |
| `ورتشين_وتيلس_كسيز_ربي_إلى_ماتريكس` | `urchin.utils.xyz_rpy_to_matrix` | دالة |
| `ورتشين_وتيلس_كونفيجور_وريجين` | `urchin.utils.configure_origin` | دالة |
| `ورتشين_وتيلس_ماتريكس_إلى_ربي` | `urchin.utils.matrix_to_rpy` | دالة |
| `ورتشين_وتيلس_ماتريكس_إلى_كسيز_ربي` | `urchin.utils.matrix_to_xyz_rpy` | دالة |
| `ورتشين_وتيلس_ونبارس_وريجين` | `urchin.utils.unparse_origin` | دالة |
| `ورتشين_وردف_URDF` | `urchin.urdf.URDF` | دالة |
| `ورتشين_وردف_URDF_اربط` | `urchin.urdf.URDF.join` | دالة |
| `ورتشين_وردف_URDF_انسخ` | `urchin.urdf.URDF.copy` | دالة |
| `ورتشين_وردف_URDF_انيمات` | `urchin.urdf.URDF.animate` | دالة |
| `ورتشين_وردف_URDF_حمّل` | `urchin.urdf.URDF.load` | دالة |
| `ورتشين_وردف_URDF_ساف` | `urchin.urdf.URDF.save` | دالة |
| `ورتشين_وردف_URDF_شو` | `urchin.urdf.URDF.show` | دالة |
| `ورتشين_وردف_URDF_فيسوال_تريميش_فك` | `urchin.urdf.URDF.visual_trimesh_fk` | دالة |
| `ورتشين_وردف_URDF_فيسوال_تريميش_فك_باتش` | `urchin.urdf.URDF.visual_trimesh_fk_batch` | دالة |
| `ورتشين_وردف_URDF_فيسوال_جيوميتري_فك` | `urchin.urdf.URDF.visual_geometry_fk` | دالة |
| `ورتشين_وردف_URDF_فيسوال_جيوميتري_فك_باتش` | `urchin.urdf.URDF.visual_geometry_fk_batch` | دالة |
| `ورتشين_وردف_URDF_كفج_إلى_فيكتور` | `urchin.urdf.URDF.cfg_to_vector` | دالة |
| `ورتشين_وردف_URDF_كوليسيون_تريميش_فك` | `urchin.urdf.URDF.collision_trimesh_fk` | دالة |
| `ورتشين_وردف_URDF_كوليسيون_تريميش_فك_باتش` | `urchin.urdf.URDF.collision_trimesh_fk_batch` | دالة |
| `ورتشين_وردف_URDF_كوليسيون_جيوميتري_فك` | `urchin.urdf.URDF.collision_geometry_fk` | دالة |
| `ورتشين_وردف_URDF_كوليسيون_جيوميتري_فك_باتش` | `urchin.urdf.URDF.collision_geometry_fk_batch` | دالة |
| `ورتشين_وردف_URDF_لينك_فك` | `urchin.urdf.URDF.link_fk` | دالة |
| `ورتشين_وردف_URDF_لينك_فك_باتش` | `urchin.urdf.URDF.link_fk_batch` | دالة |

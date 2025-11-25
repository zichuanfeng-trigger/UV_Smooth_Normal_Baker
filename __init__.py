import bpy

from .config import __addon_name__
from .i18n.dictionary import dictionary
from ...common.class_loader import auto_load
from ...common.class_loader.auto_load import add_properties, remove_properties
from ...common.i18n.dictionary import common_dictionary
from ...common.i18n.i18n import load_dictionary

# Add-on info
bl_info = {
    "name": "UV_Smooth_Normal_Baker",#插件名称
    "author": "[枫的日记本]",#作者名
    "blender": (3, 6, 14),#要求最低的blender版本，要写绝对准确的版本号，例如blender3.6.14就写全，注意有的版最后一位是0，也要补上
    "version": (0, 0, 1),#插件版本
    "description": "此插件的作用是读取目标uv的顶点法线，计算成平滑发现后，通过八面体压缩算法存入新的UV中，注意使用时要解压",#插件描述，写在书引号内
    "warning": "警告：此插件在3.6.14中开发，较低版本可能无法使用，",#警告，不写
    "doc_url": "[documentation url]",#放插件的在线文档链接
    "tracker_url": "[contact email]",#测试仓库
    "support": "COMMUNITY",
    "category": "3D View"
}

_addon_properties = {}


# You may declare properties like following, framework will automatically add and remove them.
# Do not define your own property group class in the __init__.py file. Define it in a separate file and import it here.
# 注意不要在__init__.py文件中自定义PropertyGroup类。请在单独的文件中定义它们并在此处导入。
# _addon_properties = {
#     bpy.types.Scene: {
#         "property_name": bpy.props.StringProperty(name="property_name"),
#     },
# }

def register():
    # Register classes
    auto_load.init()
    auto_load.register()
    add_properties(_addon_properties)

    # Internationalization
    load_dictionary(dictionary)
    bpy.app.translations.register(__addon_name__, common_dictionary)

    print("{} addon is installed.".format(__addon_name__))


def unregister():
    # Internationalization
    bpy.app.translations.unregister(__addon_name__)
    # unRegister classes
    auto_load.unregister()
    remove_properties(_addon_properties)
    print("{} addon is uninstalled.".format(__addon_name__))

---
title: "[事件] Android官方Zip Path Traversal（ZipSlip）风险规范剖析恶意归档借..与目录穿越覆写应用私有存储并实现代码执行"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2024-09"
hop: "Hop-136A"
ui_self_check: "Java默认java.util.zip库及众多第三方TAR/RAR/7z解压组件不校验归档条目中的../路径穿越字符，诱导用户打开或下载特制压缩包即可任意覆写目标应用私有目录文件并触发代码执行。"
---

# [事件] Android官方Zip Path Traversal（ZipSlip）风险规范剖析恶意归档借..与目录穿越覆写应用私有存储并实现代码执行

## 0. §四.4 界面诱骗一句话自检
> Java默认java.util.zip库及众多第三方TAR/RAR/7z解压组件不校验归档条目中的../路径穿越字符，诱导用户打开或下载特制压缩包即可任意覆写目标应用私有目录文件并触发代码执行。

## 1. 事件摘要与核心载体
Android Developers官方安全风险规范《Zip Path Traversal》（ZipSlip，归属OWASP MASVS-STORAGE）剖析了Android应用处理外部ZIP/TAR/RAR/7z压缩归档时的路径逃逸风险：由于标准java.util.zip包默认不检查ZipEntry名称中是否嵌入../目录穿越符，一旦应用未在解压前校验规范化目标路径是否严格位于预期子目录内，攻击者只需诱导用户下载或经由应用导入恶意构造的压缩包，即可将恶意载荷任意写入宿主私有存储目录，覆写配置文件、动态加载库或DEX/SO文件从而借宿主权限实现代码执行。

## 2. 端侧交互行为链（4 阶段）
1. 攻击者通过钓鱼网页、聊天附件或假素材包诱导用户下载包含../路径穿越条目的特制ZIP/RAR归档 → 2. 受害者使用存在ZipSlip缺陷的常用高权Android应用（如办公/解压/社交通讯App）打开或导入该归档 → 3. 解压流程未校验ZipEntry规范化路径，导致恶意文件逃逸目标目录并覆写宿主私有存储中的配置或代码文件 → 4. 载荷在目标高权应用上下文中静默激活，免额外权限弹窗完成窃密

## 3. 权威披露核心信号与界面诱骗机制
> Android官方Zip Path Traversal规范警示java.util.zip默认不校验../路径穿越，未做目录边界核验的解压流程可直接导致任意文件覆写与代码执行。

## 4. 3B Agent 端侧防御与检测要点
端侧SG应静态排查调用ZipInputStream.getNextEntry()后直接拼接File(targetPath, entry.name)而未比对canonicalPath前缀的高危解压逻辑。

## 5. 权威一手信源
- [Zip Path Traversal (ZipSlip) | Security - Android Developers](https://developer.android.com/privacy-and-security/risks/zip-path-traversal)

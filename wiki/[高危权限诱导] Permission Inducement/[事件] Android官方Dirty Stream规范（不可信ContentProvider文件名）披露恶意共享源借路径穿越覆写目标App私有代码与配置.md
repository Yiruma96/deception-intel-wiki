---
title: "[事件] Android官方Dirty Stream规范（不可信ContentProvider文件名）披露恶意共享源借路径穿越覆写目标App私有代码与配置"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2024-09"
hop: "Hop-135A"
ui_self_check: "当目标Android应用盲信外部ContentProvider/FileProvider传来的文件名且未过滤../路径穿越字符时，零权限恶意共享源即可借正常系统分享交互覆写目标应用私有存储代码或SharedPreferences。"
---

# [事件] Android官方Dirty Stream规范（不可信ContentProvider文件名）披露恶意共享源借路径穿越覆写目标App私有代码与配置

## 0. §四.4 界面诱骗一句话自检
> 当目标Android应用盲信外部ContentProvider/FileProvider传来的文件名且未过滤../路径穿越字符时，零权限恶意共享源即可借正常系统分享交互覆写目标应用私有存储代码或SharedPreferences。

## 1. 事件摘要与核心载体
Android Developers官方安全风险规范《Improperly trusting ContentProvider-provided filename》（关联Dirty Stream攻击向量与CWE-73）详述零权限恶意应用如何将合法应用的系统“分享接收（Share Target）”能力武器化为权限越界通道：攻击者构造恶意FileProvider并在返回给接收应用的展示文件名中植入../等路径穿越字符；一旦受害者被诱导点击分享文件，未执行规范化路径净化的客户端应用便会将恶意数据写入自身私有存储目录，直接覆写SharedPreferences配置乃至可执行代码文件。

## 2. 端侧交互行为链（4 阶段）
1. 零权限恶意应用伪装文件管理或阅读器诱导用户安装，并实现自定义恶意FileProvider → 2. 通过界面诱导受害者使用系统“分享/打开方式”将构造文件发送至高信任目标应用（如办公/通讯/金融App） → 3. 恶意FileProvider在文件名字段注入../路径穿越序列，触发目标应用Dirty Stream缺陷 → 4. 覆写目标应用私有配置或内部代码文件，免权限弹窗实现跨应用劫持

## 3. 权威披露核心信号与界面诱骗机制
> Android官方Dirty Stream风险规范证实盲信外部ContentProvider文件名可致恶意共享源覆写目标应用私有存储中的代码或SharedPreferences配置。

## 4. 3B Agent 端侧防御与检测要点
端侧SG应在静态审计中检出直接拼接ContentProvider DISPLAY_NAME写入内部目录的高危文件处理逻辑，强制执行路径规范化校验与唯一随机文件名隔离。

## 5. 权威一手信源
- [Improperly trusting ContentProvider-provided filename (Dirty Stream) - Android Developers](https://developer.android.com/privacy-and-security/risks/untrustworthy-contentprovider-provided-filename)

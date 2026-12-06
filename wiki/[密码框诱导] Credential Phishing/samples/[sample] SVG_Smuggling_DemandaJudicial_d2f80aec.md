---
title: "[sample] SVG HTML走私钓鱼 (DEMANDA_JUDICIAL_900124005.svg / d2f80aec) 2026-10 司法传票foreignObject界面+明文解压密码与showSaveFilePicker绕过下载拦截逆向剖析"
category: "[密码框诱导] Credential Phishing"
date: "2026-12-06"
family: "SVG_HTML_Smuggling"
platform: "Web/Desktop"
sha256: "d2f80aec3e0958788b60c90441d1ec800b4619e014fd36cfa7511b0c39326c0e"
package: "DEMANDA_JUDICIAL_900124005.svg"
parent_event: "../[事件] 企业语音留言与DocuSign电子签SVG走私钓鱼及假MDM静默纳管.md"
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\d2f80aec3e095878\\d2f80aec3e0958788b60c90441d1ec800b4619e014fd36cfa7511b0c39326c0e.svg"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\d2f80aec3e0958788b60c90441d1ec800b4619e014fd36cfa7511b0c39326c0e.zip"
sample_on_disk: true
attack_surface: ["browser_svg_html_smuggling", "file_system_access_api_write", "password_protected_zip_delivery"]
coercion_mechanisms: ["fake_judicial_lawsuit_summons_scare", "inline_archive_password_coaching", "single_crimson_cta_button"]
evasion_techniques: ["svg_foreignobject_xhtml_rendering", "hidden_svg_text_base64_zip", "show_save_file_picker_download_bypass", "password_encrypted_zip_evasion"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
---

# [sample] SVG HTML 走私钓鱼 (`DEMANDA_JUDICIAL_900124005.svg` / `d2f80aec`) 2026-10 司法传票 `foreignObject` + 明文解压密码与 `showSaveFilePicker` 绕过下载拦截逆向剖析

## 1. 样本元数据与本地落盘路径

| 维度 | 实测逆向详情 |
| --- | --- |
| 类型 / 首发时间 | **SVG HTML Smuggling (2026-10-20 首发)** → [企业文档与 SVG 走私钓鱼案](../[事件]%20企业语音留言与DocuSign电子签SVG走私钓鱼及假MDM静默纳管.md) |
| 完整 SHA-256 | `d2f80aec3e0958788b60c90441d1ec800b4619e014fd36cfa7511b0c39326c0e` |
| 载体与体积 | 独立矢量图文件 `DEMANDA_JUDICIAL_900124005.svg` / `173,384` 字节 |
| 藏匿载荷实证 | 隐藏节点 `<text id="d" style="display:none">` 存放完整 Base64 编码的加密 ZIP 归档（首部解码为 `PK` 头，内含 `DEMANDA_JUDICIAL_900124005.js` 恶意脚本） |
| 本地落盘样本路径 | [d2f80aec3e0958788b60c90441d1ec800b4619e014fd36cfa7511b0c39326c0e.svg](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/d2f80aec3e095878/d2f80aec3e0958788b60c90441d1ec800b4619e014fd36cfa7511b0c39326c0e.svg) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\d2f80aec3e095878\d2f80aec3e0958788b60c90441d1ec800b4619e014fd36cfa7511b0c39326c0e.svg`) |
| 本地加密归档包 | [d2f80aec3e0958788b60c90441d1ec800b4619e014fd36cfa7511b0c39326c0e.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/d2f80aec3e0958788b60c90441d1ec800b4619e014fd36cfa7511b0c39326c0e.zip)（密码 `infected`） |

## 2. 司法恐吓高仿界面 + `window.showSaveFilePicker` 绕过浏览器下载监控

1. **SVG 内嵌完整 XHTML 司法传票与解压口令教学**：页面借 `<foreignObject>` 与 `<body xmlns="http://www.w3.org/1999/xhtml">` 渲染出高度逼真的哥伦比亚律所司法诉讼通知（`METHALER ZAMBRANO ABOGADOS / CENTRO DE CONSULTAS JUDICIALES / NOTIFICACIÓN JUDICIAL — DEMANDA RADICADA`），列明目标企业（`PAZ PAZ S.A.S.`、税号 `900124005`）并将压缩包解压密码 **`Clave del documento: 900124005`** 直接醒目呈现于按钮上方，配文指示受害者点击猩红色按钮 `VISUALIZACIÓN DEL PROCESO` 保存 `EXPEDIENTE_900124005.zip` 后双击并输入该密码打开。
2. **优先滥用现代 File System Access API 绕过下载通道**：点击按钮后脚本从隐藏 `<text id="d">` 解码二进制数组，**优先调用 `window.showSaveFilePicker({suggestedName: 'EXPEDIENTE_900124005.zip'})` 经 `createWritable()` 直接写盘**（绕过依赖传统 HTTP 下载流的网络网关与部分浏览器下载钩子！），仅在浏览器不支持时回落 `Blob` + `<a download>`。

## 3. 面向检测体系的分层可解决性与评审边界

- **四层全覆盖（✅）**：SG 检出本地 `.svg` 文件同时包含 `<foreignObject>`、`<script>`、大段 `UEsDB`（ZIP）Base64 隐藏节点与 `showSaveFilePicker`；端侧 **`page-tagger` + `3B-Agent`** 在用户浏览该高危“司法诉讼传票 + 给出解压密码 + 催促下载运行”的网页/SVG 视图时可直接语义告警阻断。

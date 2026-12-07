---
title: "[sample] SVG HTML走私钓鱼 (DEMANDA_JUDICIAL_900124005.svg / d2f80aec) 2026-10 司法传票foreignObject界面+明文解压密码与showSaveFilePicker绕过下载拦截逆向剖析"
category: "[密码框诱导] Credential Phishing"
date: "2026-12-06"
family: "SVG_HTML_Smuggling"
platform: Web
sha256: d2f80aec3e0958788b60c90441d1ec800b4619e014fd36cfa7511b0c39326c0e
package: "DEMANDA_JUDICIAL_900124005.svg"
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
local_sample_path: "C:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\unpacked\\\\d2f80aec3e095878\\\\d2f80aec3e0958788b60c90441d1ec800b4619e014fd36cfa7511b0c39326c0e.svg"
local_archive_path: "C:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\raw\\\\d2f80aec3e0958788b60c90441d1ec800b4619e014fd36cfa7511b0c39326c0e.zip"
sample_on_disk: true
attack_surface: ["browser_svg_foreignobject", "file_system_access_api"]
coercion_mechanisms: ["fake_judicial_summons", "archive_password_coaching"]
evasion_techniques: ["svg_html_smuggling", "password_protected_zip"]
solvable_layers: ["SG", "HSDR", "page-tagger"]
track: 其他用户行为诱骗
source_pool: local_verified_archive
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: rat_loader_dropper
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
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

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`rat_loader_dropper`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger` — 页面含冒充司法传票的恐吓性文本与受密码保护的ZIP下载引导，属SG文本门控可直接命中的诱骗语义。
- **落盘二进制精确校验**：`SHA-256 = d2f80aec3e0958788b60c90441d1ec800b4619e014fd36cfa7511b0c39326c0e` · [本地样本直达](file:///C://my_huawei//端安全检测智能体//诱骗类调研wiki//corpus//samples//unpacked//d2f80aec3e095878//d2f80aec3e0958788b60c90441d1ec800b4619e014fd36cfa7511b0c39326c0e.svg)

**实证复核摘要**：纯文本 SVG 以 foreignObject 版式冒充司法传票，内置脚本将隐藏数据写出为受密码保护的 EXPEDIENTE_900124005.zip，属 HTML 走私式投递器而非凭证钓鱼页；全部行为可由明文脚本直接验证（printable_ratio 0.999）。样本应移出[密码框诱导]子轨，归入 HTML 走私/投递链。

**本地磁盘实测证据锚点**：
- svg 头部实测 `<title>Notificación Judicial — Radicado 900124005</title>`，以正式司法传票公文版式（深蓝抬头、红色分界线）制造法律恐吓，printable_ratio 0.999
- text_tail 实测脚本走 `URL.createObjectURL(new Blob([arr],{type:'application/octet-stream'}))` 挂 `<a download='EXPEDIENTE_900124005.zip'>` 自动点击，另有 showSaveFilePicker 分支失败后回落，属绕过浏览器下载拦截的目录内联走私

**自查纠偏记录（较旧版报告修正项）**：
- 分类为[密码框诱导]但 has_pwd_input=false，ui_pwd_hits 仅含 cvv 字样，无任何真实密码框/登录框/覆盖层，与凭证钓鱼口径不符
- urls 实测为空，样本为全自包含离线 SVG，无外链钓鱼域名——属本地HTML走私投递链而非线上钓鱼页
<!-- CLAUDE_AUDIT_END -->

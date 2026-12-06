---
title: "[事件] 劫持邮件会话发送HTML走私页展示解压密码诱导运行恶意镜像木马"
category: "[高危权限诱导] Permission Inducement"
prefix: "[事件]"
hop: "Hop-67B"
region: "全球"
date: "2022-12"
created: "2026-12-06"
tags:
  - "高危权限诱导"
  - "Hop-67B"
  - "端侧界面诱骗"
---

# [事件] 劫持邮件会话发送HTML走私页展示解压密码诱导运行恶意镜像木马

## 0. §四.4 界面诱骗一句话自检

> 受害者在本地浏览器打开的HTML邮件附件预览界面，被页面提示的文件保存弹窗与明文解压密码诱导，手动保存并输入密码解压运行QakBot恶意载荷。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-67B` ｜ **活跃地区**：全球 ｜ **时间**：`2022-12`
- **核心摘要**：攻击者劫持历史邮件发送内嵌脚本的HTML附件，受害者在浏览器打开后页面自动弹窗保存加密压缩包并直接展示解压密码，诱导其手动输入密码解压并运行木马。

## 2. 端侧用户诱导行为链（四步法）

1. 劫持历史邮件线程投递HTML附件 → 2. 浏览器本地解码重构加密压缩包并弹出保存框 → 3. 页面同步展示文档访问口令诱导手动解压 → 4. 受害者打开内含快捷方式触发木马加载

## 3. 一手通报与诱骗话术原话

> The HTML attachment also displays a password that the victim must use to open the encrypted zip archive that was constructed locally on the victim's machine.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

在邮件网关拦截含内嵌二进制重构逻辑的HTML附件，并管控终端对外部镜像与脚本快捷方式的执行。

## 5. 一手核验信源

1. [HTML smugglers turn to SVG images - Cisco Talos Blog](https://blog.talosintelligence.com/html-smugglers-turn-to-svg-images/)
2. [An anatomy of HEAT attacks used by Qakbot campaigns - Menlo Security](https://www.menlosecurity.com/blog/an-anatomy-of-heat-attacks-used-by-qakbot-campaigns)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] HTA_SystemUtilityActiveXDropper_0daeaf4a|[sample] HTA_SystemUtilityActiveXDropper_0daeaf4a（36.3KB Windows假系统工具HTA System Utility：借ActiveX/WScript执行隐蔽二阶段载荷）]]（`sha256:0daeaf4a0e66` · 本地实样已落盘）
- [[[sample] HTMLSmuggling_PO10272026_c5f48ff4]] — 2026-10-27 捕获的 1.44 MB 采购单（PO）主题 HTML 走私样本，完全离线无外联请求，借“在线预览不可用”与 7 秒进度延迟伪造 `File scanned and confirmed virus free` 绿标背书，在浏览器内存中将 Base64 拼装为双扩展名可执行脚本 `PO10272026.PDF.cmd` 自动落盘并指导受害者前往下载目录双击。
- [[[sample] WebSmuggle_SVG_SupabaseJudicial_c89c85ba]] — 780 KB 拉美司法强制出庭传票主题 SVG（`Citacion_de_presentacion_obligatoria_Oficina_De_Notificaciones...svg`），伪造官方生成 UUID 与时间戳，借合法云后端平台 **Supabase Public Storage** 托管恶意电子通知载荷以绕过域名信誉拦截。
- [[[sample] WebSmuggle_SVG_LegalBlob_3769fcc4]] — 2026-05-13 捕获的 986 KB 刑事措施通知主题 SVG（`SISTEMA LEGALES EN GESTIÓN Y CONTROL DE MEDIDAS PENALES_.svg`），全程零可见文本、零外链 URL，以 `<![CDATA[...]]>` 单次防重入锁与加密字符串数组在浏览器内存 `atob` + `Blob` 拼装释放恶意归档。
- [[[sample] WebSmuggle_SVG_IndetectableBlob_b4efe255]] — 2026-04-20 捕获的 634 KB 拉美债务催收主题 SVG，攻击者甚至直接将文件名后缀保留为 `_indetectable.svg`（西语“免杀/不可检测”），在可见节点注入大量随机 6 位十六进制噪音词对抗特征统计，内嵌巨型 Base64 数组客户端 Blob 走私。
- [[[sample] HTA_TurkishRFQPolyglot_ce28f64b]] — 2026-12-04 捕获的 500 KB 土耳其商贸询价诱饵 `Teklif Talebi Özkardeşler Makina Ticaret A.Ş.04-12-2026.hta`，结合 `EXIT /b` 批处理多态头、将窗口缩为 `0×0` 并移至屏外 `(-32000, -32000)` 隐身，辅以大量东亚字符噪音与 3 位十进制 `fromCharCode` 动态 `eval` 隐蔽落地远控。
- [[[sample] HTA_WealthOffscreenCSharp_c19ea9b6]] — 2026-12-05 捕获的 464 KB 同源构建器 HTA `wealth.hta`，同样以算术恒等式将窗口缩零并移至 `(-32000,-32000)`，内藏经字符位移加密的 C# `DllImport("kernel32.dll") CreateProcess` 内存加载载荷（同期变体 `0770df32caae` 更在位移态可见 `CreateProcess` 结构）。
- [[[sample] HTA_InvoicePDFXMLHTTP_6ecbb803]] — 2026-12-04 捕获的 1,622 字节极简发票双扩展名 HTA（`invoice_mc3_976878e2cc.pdf.hta`），瞬间移出屏幕外并借 `ActiveXObject("MSXML2.XMLHTTP.6.0")` 从裸 IP `171[.]22[.]133[.]62/.../invoice_mc3_976878e2cc.txt` 拉取二阶段脚本无文件执行。

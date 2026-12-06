---
title: "[APT] Tortoiseshell虚构美国退伍军人招聘门户与猎头身份诱导下载求职应用及带宏表格植入后门案"
schema_version: "2.3"
entry_type: "APT"
category: "[高危权限诱导] Permission Inducement"
region: "美国与中东"
date: "2019-09"
hop: "Hop-76B"
ui_self_check: "退伍军人与防务求职者在虚构的退伍军人招聘网站与社交猎头推荐界面中，被必须下载专属求职辅助桌面应用或启用职位薪资表格宏方可投递简历的话术诱导，手动运行伪装安装器植入间谍后门。"
---

# [APT] Tortoiseshell虚构美国退伍军人招聘门户与猎头身份诱导下载求职应用及带宏表格植入后门案

## 0. §四.4 界面诱骗一句话自检
> 退伍军人与防务求职者在虚构的退伍军人招聘网站与社交猎头推荐界面中，被必须下载专属求职辅助桌面应用或启用职位薪资表格宏方可投递简历的话术诱导，手动运行伪装安装器植入间谍后门。

## 1. 事件摘要与核心载体
思科塔洛斯与社交平台安全团队披露定向攻击组织长期运营虚假退伍军人求职网站及多平台猎头账号，精准接触军事与防务背景人员，诱导其从克隆招聘门户下载伪装成求职客户端的恶意加载器或启用带宏职位表。

## 2. 端侧交互行为链（4 阶段）
1. 在社交平台建立虚假防务猎头人设并搭建美国退伍军人专属招聘网站 → 2. 私信邀约目标访问求职门户查阅高薪防务承包商岗位 → 3. 网页弹窗提示下载专属求职辅助程序或打开受保护的职位评估表格 → 4. 目标运行安装器后在端侧静默收集系统环境画像并部署远程控制木马

## 3. 权威披露原话与界面诱骗信号
> The site prompted users to download an app, which was actually a malware downloader, deploying malicious spying tools and other malware.

## 4. 3B Agent 端侧防御与检测要点
端侧智能体在识别新兴招聘网页强制要求下载独立桌面可执行程序而非网页表单投递简历时，应提示高危求职伪装软件风险。

## 5. 权威一手信源
- [Tortoiseshell targets US military veterans in fake job campaign - Cisco Talos](https://blog.talosintelligence.com/tortoiseshell-fake-veterans/)
- [Taking Action Against Hackers in Iran (Tortoiseshell) - Meta Security](https://about.fb.com/news/2021/07/taking-action-against-hackers-in-iran/)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Windows_202611_STRRAT_JavaRAT_ProductSpecs_OLE2Macro_XLS_801e412d|Windows 2026-11 STRRAT（首次入库 Java 远控）产品规格书 Product_specifications.xls（OLE2 ThisWorkbook + wscript.shell 实样）]]（`801e412d7dfe` · `Windows` · 本地实样已落盘）
- [[samples/[sample] Windows_202611_SpanishWireTransfer_Transferencia_Xlsm_MacroDownloader_8a8aafcf|Windows 2026-11 西语银行转账诱饵 Transferencia.xlsm（Workbook_Open + WScript.Shell + xmlhttp + ADODB.Stream 实样）]]（`8a8aafcfe245` · `Windows` · 本地实样已落盘）

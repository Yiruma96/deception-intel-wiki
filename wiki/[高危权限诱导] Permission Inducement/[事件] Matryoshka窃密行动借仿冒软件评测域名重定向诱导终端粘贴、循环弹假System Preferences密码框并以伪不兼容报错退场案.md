---
title: "[事件] Matryoshka窃密行动借仿冒软件评测域名重定向诱导终端粘贴、循环弹假System Preferences密码框并以伪不兼容报错退场案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-02"
hop: "Hop-108B"
ui_self_check: "误输软件对比网站域名后被导入伪修复页粘贴终端命令，随后桌面反复弹出“System Preferences”密码框索要开机密码，输完后却弹出“Your Mac does not support this application”假报错掩人耳目。"
---

# [事件] Matryoshka窃密行动借仿冒软件评测域名重定向诱导终端粘贴、循环弹假System Preferences密码框并以伪不兼容报错退场案

## 0. §四.4 界面诱骗一句话自检
> 误输软件对比网站域名后被导入伪修复页粘贴终端命令，随后桌面反复弹出“System Preferences”密码框索要开机密码，输完后却弹出“Your Mac does not support this application”假报错掩人耳目。

## 1. 事件摘要与核心载体
Intego 披露被命名为 `Matryoshka` 的套娃式 macOS 窃密行动。攻击者抢注高仿软件评测门户的拼写错误域名（如多一个字母 `i` 的 `comparisions[.]org`），通过流量分发系统（TDS）识别 Mac 访客后展示伪造系统验证/修复指令诱导粘贴至 `Terminal.app` 执行；载荷在静默搜刮受阻后转入交互式钓鱼死循环，弹出冠以 `System Preferences` 品牌标识的原生风格密码框逼迫受害者输入管理员密码，得手并篡改重签名本地加密钱包应用后，故意弹出 `"Your Mac does not support this application. Try reinstalling or downloading the version for your system."` 假兼容性错误框降低受害者戒心、拖延报案与应急排查。

## 2. 端侧交互行为链（4 阶段）
1. **L0 域名抢注与TDS精准分流**：用户误访拼写相似的软件评测域名，经 TDS 识别 macOS 环境后跳转至终端命令诱导页。
2. **L1 终端粘贴免Gatekeeper拉起套娃脚本**：按网页提示在终端粘贴执行“修复/验证”命令，绕过浏览器下载隔离标记直接拉取多层嵌套载荷。
3. **L2 假System Preferences密码框死循环**：若静默读取受限材料失败，立即弹出伪装“System Preferences”的密码输入窗，输错或取消即循环重弹直至拿到有效凭据。
4. **L4 钱包重签名与假不兼容报错掩护**：利用密码解锁钥匙串、在 `/tmp/` 打包数据并篡改本地钱包客户端后，弹出“您的 Mac 不支持此应用，请重新下载适配版本”假报错优雅退场。

## 3. 权威披露原话与界面诱骗信号
> 该行动极具欺骗性的收尾设计在于：木马完成开机密码循环骗取与钱包篡改后，专门弹出“当前 Mac 不支持此应用”的伪系统提示，使受害者将刚才的密码框归咎于普通软件安装失败而非窃密入侵。

## 4. 3B Agent 端侧防御与检测要点
- **SG（静态图谱）**：检测脚本中同时包含 `System Preferences` 标题密码框循环与预设虚假架构/版本不兼容退出弹窗的双阶段话术模板。
- **page-tagger（页面打标）**：拦截从拼写抢注站点经多次 302 跳转落地并展示 macOS 终端复制粘贴步骤的网页。
- **HSDR + 3B Agent**：监控终端子进程触发密码框后对 `/Applications` 下硬件/桌面钱包 `.app` 执行重签名（`codesign --force`）的行为并立即阻断回滚。

## 5. 权威一手信源
- [Unpacking the 'Matryoshka' ClickFix Variant: Typosquatting, System Preferences Password Loop & Fake Compatibility Exit Prompt - Intego](https://www.intego.com/mac-security-blog/matryoshka-clickfix-macos-stealer/)

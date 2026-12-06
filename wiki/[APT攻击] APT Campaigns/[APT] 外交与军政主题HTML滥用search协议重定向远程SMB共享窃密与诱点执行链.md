---
title: "[APT] 外交与军政主题HTML滥用search协议重定向远程SMB共享窃密与诱点执行链"
category: APT攻击
tags: [APT攻击, search协议走私, SMB重定向, NTLMv2窃取, 外交军政鱼叉, HTML重定向]
created: 2026-12-06
updated: 2026-12-06
---

# [APT] 外交与军政主题HTML滥用search协议重定向远程SMB共享窃密与诱点执行链

## 1. 威胁背景与攻击范式
2026 年下半年针对欧洲外交智库与非洲军政武官机构的鱼叉攻击中，同一套 HTML 模板高频出现：页面伪装为闭门会议议程（如布鲁塞尔伊朗核危机闭门会议）或军政 Nextcloud 共享文档，通过客户端 JavaScript 检测 `navigator.userAgent` 过滤移动端、macOS 与 Firefox 访客，仅对 Windows Chrome/Edge 目标动态向 DOM 注入 `<meta http-equiv="refresh">` 标签，强制调用 Windows `search:` URI 协议并将 `crumb=location` 指向攻击者控制的公网 SMB 共享目录（同时以 `displayname` 伪造友好文件夹标题）。

## 2. 双重危害与界面诱骗逻辑
- **静默凭据泄露**：Windows Explorer 响应 `search:` 协议访问公网 SMB 路径时自动发起 NTLMv2 认证握手，导致内网哈希暴露风险。
- **原生文件管理器信任借用**：弹出伪装为“Iran Crisis”或“sharedDocument”的原生资源管理器搜索结果窗，诱导受害者双击其中伪装成 PDF/文档的远程快捷方式或载荷。

## 3. 端侧检测切入点
- **page-tagger + HSDR 跨协议阻断**：检测浏览器进程经由离线 HTML 或网页脚本拉起 `search:` / `search-ms:` 且目标 UNC 路径指向公网 IP 时立即硬拦截。
- **3B-Agent 语义核验**：识别页面隐藏正文并强制要求切换至 Windows Chrome/Edge 触发外部协议的典型定向环境探测特征。

### 实测在野样本逆向剖析（直接挂载）
- [[[sample] APT_SearchURI_SenegalMil_0336851d]] — 2026-10-04 针对塞内加尔武装部队及军备武官人员的定向 HTML 鱼叉附件，伪装 Nextcloud 共享文档，先发跟踪信标并按 UA 屏蔽移动/macOS/Firefox，仅对 Windows Chrome/Edge 动态注入 `<meta refresh>` 调用 `search:` 协议强制资源管理器打开公网 SMB 路径 `\\152[.]239[.]119[.]35\time\<id>`。
- [[[sample] APT_SearchURI_IranBrussels_ec6ee066]] — 2026-11-05 捕获的同源外交 APT HTML 样本（`Meeting_Program_Iran_Brussels_14.11.2026.html`），冒充布鲁塞尔欧洲国际关系研究所闭门专家会议议程，采用与塞内加尔武官案完全同源的 UA 过滤与 `<meta refresh>` 注入手法，重定向 Windows 资源管理器至个性化公网 SMB 路径 `\\38[.]244[.]132[.]48\iran_scenarios\i.raczynski_2\`。

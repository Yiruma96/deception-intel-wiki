# 端侧诱骗攻击情报 Wiki（Deception Intelligence Wiki · `v3.0.5 · 2,020 Pages · Hop 113`）

> **在线可浏览网页版（支持全文检索、悬浮卡片预览与知识关系图谱）**：  
> 👉 **[https://yiruma96.github.io/deception-intel-wiki/](https://yiruma96.github.io/deception-intel-wiki/)**

本仓库面向**端侧安全检测智能体**（`SG 静态图谱 + HSDR 高敏行为识别 + page-tagger 页面打标 + 端侧 3B Agent`），托管经脱敏校验的纯文本端侧诱骗情报知识库（`wiki/`、`AGENTS.md`、`SCHEMA.md`）。核心收录不变式（`AGENTS.md §0`）：聚焦施害方通过 **App/网页界面、文字话术或交互流程**诱导用户执行自损行为、且可在终端界面层取证的真实攻击事件与实采样本统计基线；所有二进制样本原包均在离线环境物理隔离，严禁上云。

## 全库规模与核心导航（突破 2,020 页 & 高危权限诱导达 1,012 页：共 2,020 篇正式档案 / 2,901 条一手信源 / 842 个独立域名 / 1,228 张逆向样本卡）

- **[总索引（全量 2,020 篇目录）](./wiki/index.md)** · **[自治测绘宪章（AGENTS.md）](./AGENTS.md)** · **[写作与分类规范（SCHEMA.md v2.3）](./SCHEMA.md)** · **[演进日志（log.md）](./wiki/log.md)**
- **专题总览与实采样本统计入口**：
  - **[本地实采样本按类统计与比例基线索引（21 篇 `[样本]` 总入口）](./wiki/%5B%E9%AB%98%E5%8D%B1%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%5D%20Permission%20Inducement/%5B%E6%80%BB%E8%A7%88%5D%20%E6%9C%AC%E5%9C%B0%E5%AE%9E%E9%87%87%E6%A0%B7%E6%9C%AC%E6%8C%89%E7%B1%BB%E7%BB%9F%E8%AE%A1%E4%B8%8E%E6%AF%94%E4%BE%8B%E5%9F%BA%E7%BA%BF%E7%B4%A2%E5%BC%95.md)**（覆盖 Android 无障碍 `1,769` 样本溯源与 `418` 款动态 UTG 实测、macOS `891` 样本 TCC/假密码框聚类与 `35` 款良性开源对照、ClickFix `3,228` 条在野黑样本话术分布及 `1,228` 张单样本逆向卡）
  - **[闭环遗留问题答辩速查卡](./wiki/%5B%E9%AB%98%E5%8D%B1%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%5D%20Permission%20Inducement/%5B%E6%80%BB%E8%A7%88%5D%20%E9%97%AD%E7%8E%AF%E9%81%97%E7%95%99%E9%97%AE%E9%A2%98%E7%AD%94%E8%BE%A9%E9%80%9F%E6%9F%A5%E5%8D%A1.md)** · **[APT 典型链条与手法孵化双向总览](./wiki/%5BAPT%E6%94%BB%E5%87%BB%5D%20APT%20Campaigns/%5B%E6%80%BB%E8%A7%88%5D%20APT%20%E5%85%B8%E5%9E%8B%E9%93%BE%E6%9D%A1%E3%80%81%E8%AF%B1%E5%AF%BC%E8%AF%9D%E6%9C%AF%E4%B8%8E%E6%89%8B%E6%B3%95%E5%AD%B5%E5%8C%96%E6%B8%85%E5%8D%95.md)** · **[端侧诱骗 APT 行动总索引（全库 279 篇 `[APT]`）](./wiki/%5BAPT%E6%94%BB%E5%87%BB%5D%20APT%20Campaigns/%5B%E6%80%BB%E8%A7%88%5D%20%E7%AB%AF%E4%BE%A7%E8%AF%B1%E9%AA%97APT%E8%A1%8C%E5%8A%A8%E6%80%BB%E7%B4%A2%E5%BC%95%EF%BC%88MOC%EF%BC%89.md)**
  - **[攻击模式与套路总库（Attack Patterns）](./wiki/%5B%E6%94%BB%E5%87%BB%E6%A8%A1%E5%BC%8F%E4%B8%8E%E5%A5%97%E8%B7%AF%5D%20Attack%20Patterns/%5B%E6%94%BB%E5%87%BB%E6%A8%A1%E5%BC%8F%E4%B8%8E%E5%A5%97%E8%B7%AF%5D%20Attack%20Patterns.md)** · **[情报信源测绘地图（2,901 条信源 / 842 域名）](./wiki/%5B%E6%83%85%E6%8A%A5%E4%BF%A1%E6%BA%90%E6%B5%8B%E7%BB%98%E5%9C%B0%E5%9B%BE%5D%20Intelligence%20Source%20Map.md)**

## 五大规范分类目录分布

| 规范分类目录 | `[事件]` | `[样本]` | `[APT]` | 合计篇数 | 核心端侧界面诱骗场景 |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **`wiki/[高危权限诱导] Permission Inducement/`** | 877 | 15 | 120 | **1,012** | Android Tiny UDP Cannon 穿透 Always-On VPN、147 万台设备住宅代理僵尸网、Midnight Mimosa 静默装 32 应用自授权限、Obad.a 隐身管理员、Manic 一键收权、Frogblight 假法院查看器；macOS Sploitlight 越 TCC 窃 Apple Intelligence、微软应用 8 项库注入窃 TCC 及 PAC/MDM 代理边界 |
| **`wiki/[金融欺诈] Financial Fraud/`** | 429 | 0 | 0 | **429** | 公域社交引流→私域客服洗脑→侧载涉诈/会议App、NFC 贴卡中继盗刷、深伪视频会议、Pix/M-Pesa/UPI/MB WAY 错位代付、Web3 多链签名欺骗 |
| **`wiki/[密码框诱导] Credential Phishing/`** | 325 | 3 | 24 | **352** | 银行与加密钱包 HTML 覆盖层、假安卓系统锁屏 PIN 视图、macOS 假系统密码框、Fullscreen BitM/BitB 登录窗、高仿各国税务/政务门户与电子身份钓鱼 |
| **`wiki/[ClickFix命令诱导] ClickFix Inducement/`** | 89 | 3 | 6 | **98** | 假全屏 Windows 更新蓝屏、macOS/Linux 跨平台终端粘贴、FileFix 资源管理器地址栏、`nslookup`/BSC 智能合约隐匿载荷、`TerminalFix` 绕过运行框禁用 |
| **`wiki/[APT攻击] APT Campaigns/`** | 0 | 0 | 129 | **129** | 暂存借诱饵文档、HTML 走私 ZIP+LNK、伪装 Word/PDF/文件夹图标双扩展名 LNK、Excel 启用宏横幅等诱导用户点击运行的定向 APT 行动孵化池 |
| **全库总计** | **1,720** | **21** | **279** | **2,020** | 另含 **4 篇**跨类 `[总览]` MOC、**1,228 张**本地实采样本逆向挂载卡与完整四件套校验（`Missing files: 0`） |

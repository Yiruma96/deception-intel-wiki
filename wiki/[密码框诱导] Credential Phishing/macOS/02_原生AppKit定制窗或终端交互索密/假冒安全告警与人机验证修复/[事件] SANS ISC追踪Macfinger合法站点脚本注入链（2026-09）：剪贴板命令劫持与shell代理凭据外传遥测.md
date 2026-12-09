# [事件] SANS ISC 追踪 Macfinger 合法站点脚本注入链（2026-09）：剪贴板命令劫持与 shell 代理凭据外传遥测

* **攻击类型**：被入侵合法网站脚本注入（水坑/定向指纹筛选） · 社会工程命令执行（ClickFix 剪贴板劫持） · 信息窃密外传
* **活跃时间与地区**：2026 年 9 月 21 日—22 日实测追踪，9 月 22 日首次定名披露（SANS ISC Diary 33360） · 全球范围广谱活跃，定向针对 macOS 环境 · 单次感染后约 33 秒内即完成载荷拉取、IP 定位、`shell/agent` 获取及至少 11 轮连续 `/api/credentials` 凭据外传
* **涉事软件与样本**：
  * **恶意活动**：Macfinger ClickFix（SANS ISC 研究员基于其针对 macOS 环境的指纹识别机制命名；此前 Ransom-ISAC 曾报道为 AMOS 变种，但 SANS ISC 指出其指标与此前记录的 AMOS 活动不完全一致）
  * **恶意注入与遥测域名**：`velvet-otter-glagceis[.]life`（脚本路径 `t.js?site=4f0529f47320472732961318d7d0dfd1`、`t.4b1009ff6c3f.js`、`ext-b.4f9db6afd06a.js`；用户追踪接口 `/collect`）
  * **载荷托管与 C2 地址**：
    * Bash 加载器：`hxxp[:]//45.150.33[.]128/92961f75b259df2?force=1`
    * arm64 载荷：`hxxp[:]//45.150.33[.]128/d4c8083a7d97?force=1`
    * x86_64 载荷：`hxxp[:]//45.150.33[.]128/2286de55f9afd?force=1`
    * C2 节点：`hxxp[:]//95.163.153[.]80:8133`（接口 `/api/t`、`/api/shell/agent`、`/api/credentials`）
    * 外部 IP 查询服务：`ipinfo[.]io`
  * **样本 SHA-256 哈希**：
    * ClickFix 剪贴板文本（581 字节）：`6606a5f18184b224a56c9cb658fa26f7fce45099da548a30a8db2c5f2c70377c`
    * Bash 加载脚本（4,674 字节）：`9d87b41c2b29ccbeac851b98f1a7dce4ab4781fec0cbc55fa6f93a6299a3d564`
    * arm64 Mach-O 载荷（33,285,040 字节）：`b68cdb1b46502fbce67ce3f8110682936d06afd2116af096e30abd4c8376b6dc`
    * x86_64 Mach-O 载荷（34,118,904 字节）：`1a3765e8cb0055ec31693b8f82ce9744106dee08368259661600b072c6805af4`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：合法网站源码注入与 macOS 访客定向指纹筛选

* **行为序列与强迫交互**：
  1. 攻击者入侵多家正常运营的合法网站（报告截图可见 WordPress 站点），在网页 HTML 源码两处植入恶意引用：先在 `<head>` 头部插入指向 `velvet-otter-glagceis[.]life` 的 `dns-prefetch` 标签，再在正文脚本区伪装为统计追踪器（`id="ganalytics-tracker-js"`）延迟加载远端脚本 `t.js?site=4f0529f47320472732961318d7d0dfd1`。
  2. 访客浏览器加载 `t.js` 后继续拉取 `t.4b1009ff6c3f.js` 与 `ext-b.4f9db6afd06a.js`，对终端环境执行指纹识别，定向筛选 macOS 主机进入后续诱骗流程。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 1 实景（报告原图）：被入侵合法 WordPress 站点 HTML 头部植入的恶意域名 dns-prefetch 标签](../../../../assets/report_screenshots/p1_perm/isc-sans-edu-f8c2e8d808_b56c4a54.png)

![阶段 1 实景（报告原图）：被入侵合法站点中伪装为 ganalytics-tracker-js 的 Macfinger 恶意脚本加载标签](../../../../assets/report_screenshots/p1_perm/isc-sans-edu-f8c2e8d808_012663fe.png)

#### 阶段 2：假人机防护弹窗展示与全流程行为追踪

* **行为序列与强迫交互**：
  1. 恶意脚本在原合法网站页面上方覆盖呈现假机器人防护页（Fake Bot Protection Page），进一步弹出 ClickFix 假验证操作指引弹窗，并将 581 字节的恶意终端命令注入剪贴板。
  2. 在展示假验证页与交互指引期间，浏览器持续高频向 `hxxps[:]//velvet-otter-glagceis[.]life/collect` 发送多次 HTTPS POST 请求，实时上报受害者环境信息并追踪其点击及放弃操作。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（原文仅说明页面呈现假机器人防护页与 ClickFix 假验证操作指引弹窗）。

#### 阶段 3：终端粘贴触发两阶段加载器与单架构 Mach-O 下载

* **行为序列与强迫交互**：
  1. 2026 年 9 月 21 日 23:12:58 UTC 实测显示，受害者按指引在 macOS 终端粘贴执行 581 字节 ClickFix 文本后，主机立即从 `45.150.33[.]128` 下载 4,674 字节的 Bash 脚本加载器（`GET /92961f75b259df2?force=1`）。
  2. 23:12:59 UTC，脚本首次向 `95.163.153[.]80:8133` 的 `/api/t` 上报执行遥测，并在同一秒根据主机架构从 `45.150.33[.]128` 下载约 33.3 MB 的 `arm64` Mach-O 载荷（`GET /d4c8083a7d97?force=1`；针对 Intel 机型则分发约 34.1 MB 的 `x86_64` 载荷 `GET /2286de55f9afd?force=1`）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：外网定位、Shell 代理拉取与秒级高频凭据外传

* **行为序列与强迫交互**：
  1. 23:13:04 至 23:13:15 UTC，感染主机持续向 `95.163.153[.]80:8133` 发送 8 次 `POST /api/t` 阶段状态上报。
  2. 23:13:20 UTC，载荷通过 HTTPS 访问 `ipinfo[.]io` 获取受控主机的公网 IP 与地理归属信息。
  3. 23:13:21 UTC，主机先向 C2 发起 `GET /api/shell/agent` 拉取远程 Shell 代理组件，随即于 23:13:21 至 23:13:31 UTC 的短短 10 秒内交替发送至少 11 次 `POST /api/credentials` 与多轮 `POST /api/t`，批量外传终端窃取的凭据数据并持续回连。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **合法站点双点伪装注入**：攻击者在被入侵 WordPress 站点的 `<head>` 与插件脚本区分别植入预解析标签与延迟加载脚本，并将恶意脚本标签的 DOM ID 命名为 `ganalytics-tracker-js`（配合 `defer` 与 `data-wp-strategy="defer"` 属性），伪装成正常站点分析工具以逃避站长排查。
* **前端交互遥测闭环**：在用户尚未执行终端命令前，诱饵页即通过 `/collect` 接口高频回传用户设备指纹与点击漏斗状态，便于攻击者监控转化率与规避分析环境。
* **高节奏多接口 C2 遥测链**：从一阶段 4.6 KB 超长行 Bash 加载器落地到获取 33–34 MB 分架构 Mach-O 二进制，再到访问 `ipinfo[.]io`、请求 `/api/shell/agent` 并高频轰炸 `/api/credentials`，全流程压缩在约 30 余秒内完成，所有回传均通过裸 IP 非标端口（TCP 8133）明文 HTTP 接口承载。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Macfinger ClickFix campaign - SANS Internet Storm Center](https://isc.sans.edu/diary/33360)

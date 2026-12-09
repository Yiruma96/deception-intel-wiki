# [事件] MITRE ATT&CK 浏览器凭据窃取规范（2026-09 更新）：跨端与 macOS 浏览器登录库与会话凭据窃取链

* **攻击类型**：凭据访问（Credential Access）——从密码存储中获取凭据（Credentials from Password Stores）：读取浏览器凭据数据库及进程内存提取凭据并实施复用
* **活跃时间与地区**：规范条目创建于 2020-02-12，于 2026-09-11 更新至版本 1.2 · 全球 Linux、Windows 与 macOS 终端环境 · 原规范未披露单一发案数、感染量或涉案金额
* **涉事软件与样本**：
  * **受影响浏览器与凭据载体**：Google Chrome、Mozilla Firefox、Safari（Keychain 托管）、Microsoft Edge（Credential Locker）、Brave、Opera、Yandex 等浏览器本地凭据存储（如 Chrome `Login Data`、Firefox 密钥与登录文件 `key3.db`/`key4.db`/`logins.json` 及 macOS `~/Library/Application Support` 相关路径）、Cookie、自动填充数据及加密货币钱包扩展存储
  * **代表性关联家族与工具**：macOS 与跨端代表包括 `BeaverTail`、`CookieMiner`、`GlassWorm`、`InvisibleFerret`、`Lokibot`、`Proton`、`XAgentOSX`、`XLoader`、`Sapphire Sleet`；其他典型家族与工具包括 `Agent Tesla`、`APT37`（`ZUMKONG`）、`APT38`、`Kimsuky`、`Lumma Stealer`、`Mimikatz`、`LaZagne`、`Raccoon Stealer`、`RedLine Stealer`、`Vidar` 等（原规范未披露样本哈希，无本地样本归档）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：窃密载荷立足与目标浏览器定位

* **行为序列与强迫交互**：
  1. 恶意程序在受害主机取得执行权限后，定位常见浏览器（Chrome、Firefox、Safari、Edge 等）的用户配置目录或扩展存储路径，或针对性投放恶意浏览器扩展以接管凭据采集入口。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：读取加密凭据库或检索进程内存

* **行为序列与强迫交互**：
  1. 载荷直接读取浏览器本地凭据数据库与配置文件（如 Chrome 登录库、Firefox 密钥库及 Safari 基于钥匙串的凭据存储），同时部分样本（如 `APT38`、`InvisibleFerret`、`CookieMiner`、`Vidar`）一并打包会话 Cookie、自动填充记录与加密货币钱包扩展数据，或检索浏览器进程内存中的明文凭据特征。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：借助系统解密机制还原明文凭据

* **行为序列与强迫交互**：
  1. 获取加密凭据数据后，攻击者调用系统级数据保护接口（如 Windows 凭据解密接口）或访问系统钥匙串服务（如 macOS Keychain 相关机制）解密还原网站账号与明文口令。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：跨系统凭据复用与检测缓解要点

* **行为序列与强迫交互**：
  1. 窃得的明文账号密码与会话令牌被用于跨平台、跨系统撞库复用，若关联域管或特权账户则将迅速放大横向控制范围。防御侧应限制浏览器本地存储敏感口令、限制恶意扩展与非授权内容，并在终端侧重点监测非浏览器本体进程异常读取凭据目录、调用系统解密接口或访问钥匙串及检查浏览器进程内存的行为。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Credentials from Password Stores: Credentials from Web Browsers, Sub-technique T1555.003 - MITRE ATT&CK](https://attack.mitre.org/techniques/T1555/003)

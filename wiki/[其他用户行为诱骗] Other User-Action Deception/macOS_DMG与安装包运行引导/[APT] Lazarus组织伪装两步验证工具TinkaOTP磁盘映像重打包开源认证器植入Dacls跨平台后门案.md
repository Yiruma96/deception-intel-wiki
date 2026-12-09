# [APT] Lazarus组织伪装两步验证工具TinkaOTP磁盘映像重打包开源认证器植入Dacls跨平台后门案

* **攻击类型**：高危权限诱导与供应链式开源工具重打包 · 伪装安全认证器 / macOS 跨平台模块化远控木马（Dacls RAT）
* **活跃时间与地区**：2020 年 4 月首次发现样本，2020 年 5 月 11 日由趋势科技（Trend Micro）披露；面向全球使用 macOS 及加密货币/双因素认证（2FA）的用户群体
* **涉事软件与样本**：
  * **伪装载体**：`TinkaOTP.dmg`（磁盘映像）、`TinkaOTP.app`（重打包自 GitHub 开源双因素身份验证工具 `MinaOTP`）、主程序 `/Contents/MacOS/TinkaOTP`
  * **隐藏载荷与持久化路径**：伪装为界面资源文件的后门载荷 `/Contents/Resources/Base.lproj/SubMenu.nib`、隐藏副本 `~/Library/.mina`、自启项 `/LaunchAgents/com.aex-loop.agent.plist` 与 `/Library/LaunchDaemons/com.aex-loop.agent.plist`、AES-CBC 加密配置文件 `/Library/Caches/com.applestore.db`
  * **恶意家族**：`Backdoor.MacOS.DACLS.A`（Lazarus 组织跨平台 Dacls RAT 的 macOS 变种）
  * **C2 与关联基础设施**：硬编码初始 C2 IP `67[.]43[.]239[.]146`、`185[.]62[.]58[.]207`；C2 通信特征字符串 `c_2910.cls` 与 `k_3872.cls`（此前曾用于 Windows/Linux 版 Dacls 与样本存储域名 `thevagabondsatchel[.]com` 通信）；第二变种载荷下载 URL `https[://]loneeaglerecords[.]com/wp-content/uploads/2020/01/images[.]tgz.001`（解析 IP `50[.]87[.]144[.]227`）
  * **SHA-256 哈希**：
    * `d3235a29d254d0b73ff8b5445c962cd3b841f487469d60a02819c0eb347111dd`（`TinkaOTP.dmg`）
    * `fea0bd961d8d72642a3e1cb92b6ac084a9680eaef816ad414e282f6ea87d52c6`（`TinkaOTP.app`）
    * `7b8792025aacff5dacb3a9121ec2f5bfa33d5932d1f43b9ad0d518c55c6e1298`（`/Contents/MacOS/TinkaOTP`）
    * `846d8647d27a0d729df40b13a644f3bffdc95f6d0e600f2195c85628d59f1dc6`（`/Contents/Resources/Base.lproj/SubMenu.nib`）
    * 其他关联 `TinkaOTP.app` 样本：`e5b842784cc3e9bc0376915d2d823c3e4e076d29b5fb98ea69ff9a56b0f4a54a`、`216a83e54cac48a75b7e071d0262d98739c840fd8cd6d0b48a9c166b69acd57d`、`7e8a086319a218732dde5a749afdd9813d3047eaeef511e0374ca64fd8d0d033`、`899e66ede95686a06394f707dd09b7c29af68f95d22136f0a023bfd01390ad53`、`90fbc26c65e4aa285a3f7ee6ff8a3a4318a8961ebca71d47f51ef0b4b7829fd0`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装安全认证工具投放与磁盘映像挂载

* **行为序列与强迫交互**：
  1. 攻击者（Lazarus 组织）瞄准有双因素身份验证（2FA）需求的用户（尤其是使用动态口令工具管理加密货币钱包与交易所账户的目标），基于 GitHub 开源 macOS 认证器项目 `MinaOTP` 进行二次打包。
  2. 攻击者将木马化后的程序封装为 `TinkaOTP.dmg` 苹果磁盘映像（DMG）应用包进行分发，诱导用户下载并挂载磁盘映像。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段外部投放网页或社交话术。

#### 阶段 2：启动伪装双因素认证界面掩护载荷释放

* **行为序列与强迫交互**：
  1. 受害者挂载 `TinkaOTP.dmg` 并运行 `TinkaOTP.app`；应用启动后在 macOS 顶部菜单栏展示与开源 `MinaOTP` 几乎完全一致的双因素动态口令管理弹窗界面，支持正常的动态码添加、导入与导出操作，初始阶段无任何肉眼可见的异常行为。
  2. 在正常 OTP 界面掩护下，主可执行文件 `/Contents/MacOS/TinkaOTP` 静默执行 Shell 复制命令，将应用包内伪装为界面资源文件的 `/Contents/Resources/Base.lproj/SubMenu.nib`（实为 Dacls 后门 Mach-O 可执行文件）释放为隐藏文件 `~/Library/.mina`。
  3. 趋势科技还发现另一变种：其捆绑包内不包含 `SubMenu.nib`，而是从硬编码地址 `https[://]loneeaglerecords[.]com/wp-content/uploads/2020/01/images[.]tgz.001` 下载压缩载荷并解压出同一隐藏后门文件执行。
* **真实诱骗原话 / 界面文案**：

> **【TinkaOTP 菜单栏伪装 OTP 管理界面按钮与条目文案】**
> * `"Import"`（导入） / `"Export"`（导出） / `"Add"`（添加）
> * `"Chrome / chrome / 922744"`（动态口令展示条目）

![阶段 2 实景（报告原图）：左侧为恶意 TinkaOTP 运行后的菜单栏 2FA 弹窗界面，右侧为 GitHub 开源原型 MinaOTP 界面，两者布局与功能按钮高度一致](../../assets/report_screenshots/p1_perm/www-trendmicro-com-67bf8f7e21_0abfb453.png)

#### 阶段 3：创建系统持久化驻留与加密 C2 配置初始化

* **行为序列与强迫交互**：
  1. 恶意程序通过写入 `/LaunchAgents/com.aex-loop.agent.plist` 与 `/Library/LaunchDaemons/com.aex-loop.agent.plist`，将隐藏文件 `~/Library/.mina` 注册为系统启动自启项。
  2. 后门启动后检查本地是否存在配置文件；若不存在，则将硬编码初始 C2 地址（`67[.]43[.]239[.]146` 与 `185[.]62[.]58[.]207`）及远程会话信息写入 `/Library/Caches/com.applestore.db` 并使用 AES-CBC 算法加密保存；后续新会话启动时先解密该配置，并可依据 C2 下发指令动态重写更新服务器 IP。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：模块化插件动态加载与全维度远控窃密

* **行为序列与强迫交互**：
  1. 后门与 C2 建立 HTTP POST 通信（使用与 Windows/Linux 版 Dacls 相同的协议格式及特征字符串 `c_2910.cls`、`k_3872.cls`），解析服务端响应头后按模板初始化并调度 7 类功能插件：
  2. **远程命令与反向 Shell（`Plugin_CMD`）**：将接收指令写入并调用 `/bin/bash` 在终端执行，并可根据数据包参数启动反向 Shell。
  3. **文件搜刮与篡改（`Plugin_FILE`）**：扫描指定目录，对文件执行打开、读取、写入、删除与下载回传。
  4. **进程探测与管控（`Plugin_PROCESS`）**：采集运行中进程的用户名、UID、GID 与父进程 ID（PPID），并支持创建或终止进程。
  5. **网络探测、内网代理与系统信息回传（`Plugin_TEST`、`Plugin_RP2Pv`、`Plugin_LOGSEND`、`PLUGIN_SOCKS`）**：测试指定目标网络连通性；建立连接受控端与真实 C2 的反向 P2P 代理；调用 `start_scan_worm` 扫描系统信息并外传至日志服务器；启动 macOS 独有的 SOCKS4 线程（`plugin_socks`）用于 SSL 代理通信。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **应用资源后缀伪装**：主程序 `/Contents/MacOS/TinkaOTP` 保留了与 `MinaOTP` 相同的 OTP 模块及界面，却将核心后门二进制伪装成 macOS Interface Builder 编译界面资源文件 `/Contents/Resources/Base.lproj/SubMenu.nib`，再通过 Shell 命令将其复制为隐藏点文件 `~/Library/.mina` 绕过常规人工排查。
* **字符串拆分混淆**：在反汇编代码中，用于加载 C2 IP 与插件名的敏感字符串被刻意拆分（首字符与后续字符分离），以规避静态字符串特征扫描。
* **7 大插件模板映射**：

| 插件名称 | 关键特征字符串 | 核心能力 |
| :--- | :--- | :--- |
| `Plugin_CMD` | `/bin/bash` | 执行接收到的 Shell 命令、建立反向 Shell |
| `Plugin_FILE` | `plugin_file` | 目录扫描、文件下载、打开、写入与删除 |
| `Plugin_PROCESS` | `plugin_process` | 采集进程信息（username/UID/GID/PPID）、创建与终止进程 |
| `Plugin_TEST` | `plugin_test` | 测试到 C2 指定地址的网络连通性 |
| `Plugin_RP2Pv` | `plugin_reverse_p2p` | 在受控端与另一台 C2 之间搭建代理中继流量 |
| `Plugin_LOGSEND` | `logsend` | 调用 `start_scan_worm` 扫描系统并向日志服务器发送采集日志 |
| `PLUGIN_SOCKS` | `plugin_socks` | 启动 SOCKS4 线程建立 SSL 事务代理（Windows/Linux 变种中未见） |

* **跨平台同源证据**：硬编码字符串 `c_2910.cls` 与 `k_3872.cls`、HTTP POST 通信报文格式与 2019 年 12 月发现的 Windows/Linux 版 Dacls 完全一致；`Plugin_PROCESS` 采用间接寻址方式先解析插件内部函数地址再执行服务端传入参数。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Lazarus' MacOS Dacls RAT Disguised as TinkaOTP Authenticator App](https://www.trendmicro.com/en/research/20/e/new-macos-dacls-rat-backdoor-show-lazarus-multi-platform-attack-capability.html)

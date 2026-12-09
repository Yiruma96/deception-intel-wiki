# [sample] APT_WildPressure_GuardPython_1448f34f（卡巴斯基披露中东工业 APT WildPressure 跨平台 Python 植入体 Guard.py）

* **攻击类型**：APT 定向工业间谍渗透（跨平台纯脚本后门植入体 · `LaunchAgents` 伪装 Apple 系统标识持久化）
* **活跃时间与地区**：2021 年由 Kaspersky（Securelist）披露 macOS 载荷 `Guard.py` · 中东地区（重点针对中东油气与工业相关目标） · 实测纯文本 Python 源码 `Guard.py` 体积 `61,283` 字节（共 `1,774` 行），脱离 Mach-O/PE 编译依赖实现 Windows/macOS/Linux 跨平台统一调度
* **涉事软件与样本**：
  * **威胁组织与家族**：`WildPressure`（又名 `Milum` 木马家族）
  * **核心载荷文件**：`WildPressure/Guard.py`（`61,283` 字节纯 Python 2 源码，无二进制编译头与代码签名）
  * **持久化伪装标识**：写入 `~/Library/LaunchAgents/com.apple.pyapple.plist`，内部任务标签 `Label` 设为 `apple.scriptzxy.plist`；运行时配置落地为 `~/.appdata/grconf.dat`（Windows 下为 `%appdata%\Microsoft\grconf.dat`），单实例锁文件为临时目录 `glocked.tmp`
  * **高危能力与模块**：内置 8 类远控指令（执行命令 `Execution`、下载 `Download`、上传 `Upload`、自更新 `Update`、自清理卸除 `Cleanup`、运行时周期重配 `RuntimeCMDConfig`、系统与杀软信息采集 `SystemInfo` / `SystemInfo_OSX`、心跳 `Nothing`），并集成 `Xor` 加密、`XmlSerialization` 序列化与 `urllib2` HTTP/HTTPS 通信
  * **SHA-256 哈希**：
    * 主载荷 `Guard.py`：`1448f34fcde1e6d7df000c38a61c3dd6d5fd304f9ad60cadfa3deb875b6b088f`
    * 原始归档 `WildPressure.zip`：`7864bb4e75790e34425b5273b9962985d2cac11458348d1da3962f5a44f6817b`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/WildPressure-APT_1448f34fcde1_WildPressure.zip`；解包实体：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/WildPressure-APT_1448f34fcde1e6d7.py`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：面向中东油气工业的定向投递与初始执行

* **行为序列与强迫交互**：
  1. **纯脚本跨平台投递**：WildPressure 组织面向中东油气工业目标实施定向投递，将名为 `Guard.py` 的完整 Python 2 植入体（`61,283` 字节）投入受害主机。由于载荷本身为明文 Python 源码而非编译型 Mach-O/PE 可执行文件，天然避开了针对二进制头与 Mach-O 代码签名的传统拦截。
  2. **跨平台单实例与诱饵释放检查**：入口逻辑读取临时目录下的 `glocked.tmp` 实现单实例互斥；当在 Windows 平台且以打包形态（非 `.py` 脚本直接执行）运行时，若出现异常退出或满足条件，则调用 `CrossPlatformTools.binded_resource_file(guard.BindFileName)` 释放绑定诱饵文件掩护；在 macOS（`OSType.OSX == "Darwin"`）下则先通过 `launchctl list` 检查当前进程是否已由守护进程拉起，若后台实例已运行则直接静默退出。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（源码中无前端弹窗或终端社工提示文本）。

#### 阶段 2：配置解析与持久化文件伪装（`com.apple.pyapple.plist`）

* **行为序列与强迫交互**：
  1. **提取内嵌配置块**：`RCDataConfig.read_config` 以二进制模式读取自身文件，定位标记 `*grds*` 与 `*grde*` 之间的配置块（Windows 使用 `find`，macOS 使用 `rfind`），经 Base64 解码后按 `##` 切分出版本号、客户端序列号 `serial`、按 `**` 分隔的 C2 中继 URL 列表、异或密钥 `enc_key`、超时及轮询间隔（`short_time_s` / `long_time_s`）等运行参数；若尚未生成随机标识，则补充 10 位随机小写字母生成序列号并经 XOR 加密写入 `glocked.tmp`。
  2. **冒充 Apple 命名植入 `LaunchAgents`**：若启动参数不包含 `/s`，macOS 下调用 `RunOnOSX_UserDeamon.add_startup`，将硬编码的 Base64 XML 属性列表解码并替换占位符 `[pyscript]` 为当前路径，写入 `~/Library/LaunchAgents/com.apple.pyapple.plist`，内部 `Label` 设为 `apple.scriptzxy.plist` 并配置 `<key>KeepAlive</key><true/>`，随后执行 `os.system("launchctl load -w " + self.path_plist)` 强制立即加载并维持开机自启。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（伪装体现于持久化 plist 文件名与 `Label` 字段的 Apple 命名仿冒，不向用户展示交互窗口）。

#### 阶段 3：静默宿主机侦察与安全软件探测

* **行为序列与强迫交互**：
  1. **宿主机指纹与操作系统采集**：初始化命令映射表后，`Guard` 依据 `platform.system()` 选择对应操作系统分支。在 macOS 上通过 `SystemInfo_OSX` 收集主机名 `platform.node()`、macOS 版本与内核发行号以及硬件架构 `platform.machine()`，以 `###` 拼接上报。
  2. **本地安全软件枚举**：`CrossPlatformTools.get_antivirus_applications()` 执行 `ls /Applications` 遍历应用目录，定向比对 `kaspersky security.app`、`kaspersky anti-virus for mac.app`、`intego`、`sophos anti-virus.app`、`virusbarrier.app` 与 `mcafee internet security.app` 等 6 类杀毒软件的存在状态。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（全程通过系统子进程在后台静默采集）。

#### 阶段 4：定时回连 C2 与全功能远控指令调度

* **行为序列与强迫交互**：
  1. **动态退避心跳与加密传输**：`GuardTimer` 线程按 `short_time_s` 至 `long_time_s` 退避周期定时唤醒，将 `ClientData` 经 `xml.etree.ElementTree` 序列化为 XML 并执行 `Xor` 加密，通过 `Transmission.send_request` 以 `application/x-www-form-urlencoded` 表单 POST 至随机选取的中继 URL（在 Python 2.7.9+ 脚本模式下显式使用 `ssl._create_unverified_context()` 忽略 HTTPS 证书校验）。
  2. **多指令执行与远程卸除**：解码服务端返回的 XML 指令后按 `CommandsEnum` 分发执行：包括通过 `subprocess.Popen` 执行任意系统命令（`Execution`）、下载/上传文件（`Download`/`Upload`）、在线更新载荷并替换持久化项（`Update`）、动态调整心跳周期并持久化至 `~/.appdata/grconf.dat`（`RuntimeCMDConfig`），以及收到 `Cleanup` 指令时执行 `launchctl unload -w <plist> && rm <plist>` 清理自身驻留痕迹。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **macOS `LaunchAgents` 伪装命名与持久化实现（实样 `Guard.py` 第 170–172、441–466 行）**：
  * 硬编码 `com.apple.pyapple.plist` 与 `apple.scriptzxy.plist` 仿冒 Apple 系统守护进程命名，并内嵌 Base64 编码的 plist 模板：
    ```python
    PLIST_FILE_NAME = "com.apple.pyapple.plist"
    PLIST_SIGN_KEY = "apple.scriptzxy.plist"

    class RunOnOSX_UserDeamon(IStartup):
        def __init__(self):
            if(CrossPlatformTools.isScript()):
                self.plist_base64='PD94bWwgdmVyc2lvbj0iMS4wIiBlbmNvZGluZz0iVVRGLTgiPz4NCjwhRE9DVFlQRSBwbGlzdCBQVUJMSUMgIi0vL0FwcGxlLy9EVEQgUExJU1QgMS4wLy9FTiIgImh0dHA6Ly93d3cuYXBwbGUuY29tL0RURHMvUHJvcGVydHlMaXN0LTEuMC5kdGQiPg0KPHBsaXN0IHZlcnNpb249IjEuMCI+DQo8ZGljdD4NCiAgICA8a2V5PkxhYmVsPC9rZXk+DQogICAgPHN0cmluZz5hcHBsZS5zY3JpcHR6eHkucGxpc3Q8L3N0cmluZz4NCiAgICA8a2V5PlByb2dyYW1Bcmd1bWVudHM8L2tleT4NCiAgICA8YXJyYXk+DQogICAgICAgIDxzdHJpbmc+L3Vzci9iaW4vcHl0aG9uPC9zdHJpbmc+DQogICAgICAgIDxzdHJpbmc+W3B5c2NyaXB0XTwvc3RyaW5nPg0KICAgIDwvYXJyYXk+DQogICAgPGtleT5LZWVwQWxpdmU8L2tleT4NCiAgICA8dHJ1ZS8+DQo8L2RpY3Q+DQo8L3BsaXN0Pg=='
            ...
            self.path_plist = os.path.join(os.environ['HOME'],'Library','LaunchAgents',PLIST_FILE_NAME)
    ```
  * 该 `plist_base64` 解码后的完整 XML 配置明文为：
    ```xml
    <?xml version="1.0" encoding="UTF-8"?>
    <!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
    <plist version="1.0">
    <dict>
        <key>Label</key>
        <string>apple.scriptzxy.plist</string>
        <key>ProgramArguments</key>
        <array>
            <string>/usr/bin/python</string>
            <string>[pyscript]</string>
        </array>
        <key>KeepAlive</key>
        <true/>
    </dict>
    </plist>
    ```
* **跨平台配置边界与安全软件检测列表（实样 `Guard.py` 第 246–264、1663–1672 行）**：
  * `RCDataConfig` 从自身文件尾部的 `*grds*...*grde*` 标记截取 Base64 配置串；`CrossPlatformTools.get_antivirus_applications()` 列出 `/Applications` 检索主流 macOS 安全产品：
    ```python
    class RCDataConfig(IConfig):
        def read_config(self, file_path):
            file = open(file_path, 'rb')
            file_content = file.read()
            file.close()
            if (platform.system()== OSType.Windows):
                idxs = file_content.find('*grds*')
                idxe = file_content.find('*grde*')
            if (platform.system()== OSType.OSX):
                idxs = file_content.rfind('*grds*')
                idxe = file_content.rfind('*grde*')
            return file_content[idxs + 6:idxe]

    @staticmethod
    def get_antivirus_applications():
        anti_list=['kaspersky security.app','kaspersky anti-virus for mac.app' ,'intego', 'sophos anti-virus.app' ,'virusbarrier.app','mcafee internet security.app']
        terminal = subprocess.Popen(["ls" ,"/Applications"] ,  stdout=subprocess.PIPE)
        ...
    ```
* **远程清理与后台通信特征（实样 `Guard.py` 第 575–602、913–918 行）**：
  * 通信层使用 `urllib2` 并调用 `ssl._create_unverified_context()` 跳过证书校验；自清理命令执行 `launchctl unload -w <plist_path> && rm <plist_path>` 彻底擦除持久化锚点；线程管理采用 `SIGTERM = 15` 递归终止子进程树。
  * 注：实样中具体 C2 中继地址由外部注入至 `*grds*...*grde*` 配置段，该 61,283 字节源码文件本身未硬编码 C2 明文域名或 IP。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Securelist (Kaspersky): WildPressure targets macOS（本地实样归档附带链接）](https://securelist.com/wildpressure-targets-macos/103072/)
  * [VirusTotal: Guard.py 样本分析页（本地实样归档附带链接）](https://www.virustotal.com/gui/file/1448f34fcde1e6d7df000c38a61c3dd6d5fd304f9ad60cadfa3deb875b6b088f/)
* **真实下载样本**：
  * `WildPressure-APT`（`WildPressure/Guard.py`）| SHA-256：`1448f34fcde1e6d7df000c38a61c3dd6d5fd304f9ad60cadfa3deb875b6b088f`（归档 `WildPressure.zip` SHA-256：`7864bb4e75790e34425b5273b9962985d2cac11458348d1da3962f5a44f6817b`）| 来源：`Objective-See` | 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/WildPressure-APT_1448f34fcde1_WildPressure.zip`；解包实体：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/WildPressure-APT_1448f34fcde1e6d7.py`

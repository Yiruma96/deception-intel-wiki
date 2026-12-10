# [sample] ModStealer_CrossPlatformNodeJS_75484707（ModStealer 2025-09 跨平台 Node.js 窃密脚本：多系统持久化驻留与全盘凭据及钱包收割）

* **攻击类型**：跨平台 Node.js 信息窃密脚本（`ModStealer`） · 伪装开发工程/静默脚本投递 + Windows/macOS/Linux 三平台持久化驻留 + 通配符全盘收割开发密钥、浏览器数据与加密钱包，辅以剪贴板监控与静默截屏
* **活跃时间与地区**：2025-09 曝光 · 来源 `Objective-See` 样本归档 · 面向跨平台研发人员与加密货币用户（覆盖 Windows / macOS / Linux）；原归档记录指出其在 2025 年 9 月曝光初期主流杀软检出率为零，未披露具体受害规模与涉案金额
* **涉事软件与样本**：
  * **归档载荷与成员文件**：原始归档包 `ModStealer.zip`（SHA-256：`ef519a3563b58fa2642dd7018f589d7107bbcc218221b77f4c6f50962017cf79`，体积 `244,824` 字节）包含 4 个成员：`ModStealer/decoded.js`（核心载荷，实测 `270,709` 字节明文混淆 JavaScript）、`ModStealer/com.apple.system.session.plist`、`ModStealer/readme.txt`、`ModStealer/sysupdater.dat`
  * **恶意家族**：`ModStealer`
  * **C2 与外传接口（实测提取自 `./modules/config` 与网络模块）**：`uid: "502"`、`ukey: 502`、`type: 5`、`serverIp: "95.217.121.184:7575"`、`serverUploadIP: "95.217.121.184:7575"`；接口路径包括 `hxxp://95[.]217[.]121[.]184:7575/api/service/makelog`、`hxxp://95[.]217[.]121[.]184:7575/api/service/process/${config.uid}`、`hxxp://95[.]217[.]121[.]184:7575/upload` 与 `hxxp://95[.]217[.]121[.]184:7575/api/indexing/submit-file`
  * **高危行为能力**：Windows 写入 `HKCU\...\Microsoft\Windows\CurrentVersion\Run`（值名 `WindowsUpdate`）并释放 `svchost.vbs` / `svchost.ps1` / `powershell.exe -ExecutionPolicy Bypass` 隐藏启动器；macOS 写入 `~/Library/LaunchAgents/com.apple.system.session.plist` 并调用 `launchctl load` 及 `osascript`（添加隐藏登录项、执行 `screencapture -x` 截屏、监控剪贴板）；Linux 写入 Shell 配置文件、`crontab` 与 `systemd` 用户服务；按通配符扫描 `.env`、私钥、配置文件与浏览器钱包并支持远控文件浏览回传
  * **核心载荷 SHA-256**：`754847071523c4ab549693e433ec7887659f3c4ed383aac0434cd45f509ad0f2`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Cross-Platform/malicious_samples/raw_archives/ModStealer_754847071523_ModStealer.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Cross-Platform/malicious_samples/payloads/ModStealer_754847071523c4ab.js`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：跨平台 Node.js 脚本包裹投递与静默触发

* **行为序列与强迫交互**：
  1. 攻击者将 270 KB 高度混淆的跨平台 Node.js 载荷（`decoded.js`）连同伪装的 macOS 系统服务配置 `com.apple.system.session.plist`、辅助数据文件 `sysupdater.dat` 与 `readme.txt` 一并打包投递给目标开发者或终端用户。
  2. 当样本在 Node.js 环境中运行后，全程在后台静默初始化配置与持久化逻辑，不弹出任何系统密码框、登录网页或欺骗性交互提示界面。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：按操作系统分支建立三端持久化驻留

* **行为序列与强迫交互**：
  1. 脚本依据 `os.platform()`（如 `os.platform()==='win32' ? 'cmd.exe' : '/bin/bash'`）分别执行对应平台模块：
     * **Windows（`./modules/startup/windows`）**：生成系统仿冒名包装脚本 `svchost.vbs` 与 `svchost.ps1`，向注册表 `HKCU\...\Microsoft\Windows\CurrentVersion\Run` 写入键值 `WindowsUpdate`（指向 `wscript.exe "${wrapperPath}"`），并生成 `powershell.exe -ExecutionPolicy Bypass -File ... >nul 2>&1` 隐藏批处理启动器。
     * **macOS（`./modules/startup/macos`）**：在 `~/Library/LaunchAgents/` 写入伪装系统服务 `com.apple.system.session.plist`（配置 `RunAtLoad`、`KeepAlive`、`ProcessType=Background`、`Hide=true`）并执行 `launchctl load`；备选通过 `osascript` 调用 `System Events` 添加隐藏登录项，或写入 Shell Profile。
     * **Linux（`./modules/startup/linux`）**：依次尝试写入用户 Shell Profile、查询 `crontab -l` 并通过 `echo '${newCrontab}' | crontab -` 添加用户级定时任务，以及注册 `systemd` 用户服务。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：全盘通配符收割开发凭据、监控剪贴板并回传 C2

* **行为序列与强迫交互**：
  1. 样本加载 `./modules/exfiltration/{windows,linux,macos}`，跳过系统目录及 `node_modules`、`.git`、`cache` 等缓存路径，对用户主目录展开递归扫描，按通配符精准收割开发密钥、`.env` 环境变量文件、云 API Key、数据库配置及加密钱包数据。
  2. 同时通过 `./modules/socket`、`./modules/filebrowserV2`、`./modules/screenshot/macos`（基于 `osascript` 调用 `screencapture -x`）及 `./modules/monitorClipboard/macos` 持续执行目录索引缓存（`~/.indexing-cache/${realUid}.json`）、剪贴板监控与截屏回传，并将采集文件与日志通过 HTTP POST 传回 `95.217.121.184:7575`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **外层混淆壳与内嵌模块化注册表（`moduleRegistry`）**：
  * 本地解包实体 `75484707_decoded.js` 为 `270,709` 字节明文 JavaScript，头部以自防御反调试闭包 `const w89_d = function() ...` 及正则死循环检测 `search("(((.+)+)+)+$")` 开篇，内部将完整跨平台功能拆分打包在 `moduleRegistry[...]` 中，无须依赖外部下载核心代码。
* **硬编码 C2 配置与敏感文件通配符清单（实测摘自 `75484707_decoded.js`）**：
```javascript
// ./modules/config
const config = {
  uid: "502",
  ukey: 502,
  type: 5,
  serverIp: "95.217.121.184:7575",
  serverUploadIP: "95.217.121.184:7575",
};

// ./modules/exfiltration/{windows,linux,macos}
const sensitivePatterns = [
  "*.env", "*.key", "*.pem", "*.p12", "*.pfx", "*.crt", "*.cer",
  "*wallet*", "*password*", "*secret*", "*config*", "*credential*",
  "*.json", "*.xml", "*.yaml", "*.yml", "*.ini", "*.conf",
  "*private*", "*auth*", "*token*", "*api*", "*database*"
];
```
* **macOS 伪装驻留配置文件（实测摘自 `8a14beee_com.apple.system.session.plist`）**：
```xml
<dict>
    <key>Label</key>
    <string>com.apple.system.session</string>
    <key>ProgramArguments</key>
    <array>
        <string>${nodePath}</string>
        <string>./client-auto-install.js</string>
    </array>
    <key>RunAtLoad</key><true/>
    <key>KeepAlive</key><true/>
    <key>ProcessType</key><string>Background</string>
    <key>AbandonProcessGroup</key><true/>
    <key>Hide</key><true/>
</dict>
```
* **抗分析与隐蔽工程特征**：
  * 命名伪装为 `com.apple.system.session`、`WindowsUpdate`、`svchost.vbs`、`svchost.ps1` 与 `sysupdater.dat`，混用苹果与微软系统服务命名降低排查人员警觉；索引缓存支持压缩 JSON（`.json.gz`）后分批向 `/api/indexing/submit-file` 上传。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇由原样本归档记录及本地实样静态逆向整理；所属专题关联 [[事件] ModStealer与PokerStealer与Activator跨形态脚本及盗版激活器窃取macOS口令与1Password钥匙串](../%5B%E5%AF%86%E7%A0%81%E6%A1%86%E8%AF%B1%E5%AF%BC%5D%20Credential%20Phishing/macOS/02_%E5%86%B7%E5%90%AF%E5%8A%A8%E5%8D%95%E6%8C%89%E9%92%AE%E9%94%81%E6%AD%BB%E4%B8%8E%E6%9C%AC%E5%9C%B0%E9%AA%8C%E5%AF%86%E5%BE%AA%E7%8E%AF/%E4%BC%AA%E9%80%A0%E7%BB%84%E4%BB%B6%E6%8D%9F%E5%9D%8F%E6%88%96%E5%AE%89%E5%85%A8%E6%9B%B4%E6%96%B0%E6%8A%A5%E9%94%99%E8%AF%9D%E6%9C%AF/%5B%E4%BA%8B%E4%BB%B6%5D%20ModStealer%E4%B8%8EPokerStealer%E4%B8%8EActivator%E8%B7%A8%E5%BD%A2%E6%80%81%E8%84%9A%E6%9C%AC%E5%8F%8A%E7%9B%97%E7%89%88%E6%BF%80%E6%B4%BB%E5%99%A8%E7%AA%83%E5%8F%96macOS%E5%8F%A3%E4%BB%A4%E4%B8%8E1Password%E9%92%A5%E5%8C%99%E4%B8%B2.md)）。
* **真实下载样本**：
  * **来源池**：Objective-See 样本归档（`ModStealer.zip`，SHA-256：`ef519a3563b58fa2642dd7018f589d7107bbcc218221b77f4c6f50962017cf79`）
  * **核心载荷 SHA-256**：`754847071523c4ab549693e433ec7887659f3c4ed383aac0434cd45f509ad0f2`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Cross-Platform/malicious_samples/raw_archives/ModStealer_754847071523_ModStealer.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Cross-Platform/malicious_samples/payloads/ModStealer_754847071523c4ab.js`
  * **本地历史归档样本路径**：[75484707_decoded.js](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/754847071523c4ab/inner_extracted/75484707_decoded.js)（加密归档包：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\ModStealer.zip`，密码 `infect3d`）

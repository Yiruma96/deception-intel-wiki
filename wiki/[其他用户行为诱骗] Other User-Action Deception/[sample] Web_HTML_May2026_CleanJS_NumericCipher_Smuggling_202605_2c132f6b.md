# [sample] 数值密码表混淆且零可见正文的 MSHTA/HTML 静默钱包窃密与远控加载样本（2c132f6b）

* **攻击类型**：其他用户行为诱骗（Web/MSHTA 脚本化投递与无界面窃密加载器） · 采用工程化语义驼峰命名、无 `<body>` 纯 `<head><script>` 架构及逐样本动态漂移数值异或密码表，在 HTTP/HTTPS 宿主上下文下通过 ActiveX 执行主机侦察、加密钱包与浏览器扩展资产排查、计划任务持久化及二阶段模块拉取
* **活跃时间与地区**：2026-05-27 首次捕获（MalwareBazaar，原始交付文件名登记为 `Berlin_Template_Daily_40.html`，同集群还见 `Office_Data_Primary_219.html`、`Finance_Quantum_Archive_588.html` 等动态命名变体） · 具体受影响地区、受害规模与涉案金额未在原始档案中披露
* **涉事软件与样本**：
  * **样本文件名与体积**：原始归档记录名 `Berlin_Template_Daily_40.html`（本地落盘哈希文件实测 `195,118` 字节，无 `<body>` 节点、无 `<form>` 与密码输入框）
  * **恶意家族与归类**：`CleanJS-Numeric-HTMLSmuggling`（原档案曾关联至 `LokiBot`，本地字节静态解混淆证实为基于 ActiveX/WSH 的加密货币资产定向侦察与远控加载框架）
  * **外联地址与关键标识（已去活）**：`hxxps://magnusworkspace[.]com`（检测到目标钱包后直接以 `mshta.exe` 拉起）；`hxxps://ccleaner[.]gl`（主控回连端点，含 `connect`、`getUpdates`、`getModule?name=`、`approveUpdate?id=` 接口）；计划任务前缀 `CCleanerTaskID`；版本标识 `4.1.1`；密钥/标识 `0KWR1ML8TRNX6DVMWATG`
  * **针对软件与高敏目标**：`Ledger Live`、`Trezor`（`\@trezor`）、`Atomic`、`Exodus`、`Guarda`、`KeepKey`、`BitBox02` 桌面钱包，以及 Chrome/Edge/Brave/Opera 等数十款 Chromium 系浏览器的 `User Data` 与加密钱包扩展存储目录；另排查 `CrowdStrike Falcon`（`csfalconservice`）及沙箱主机名/用户名 `AZURE-PC`、`Bruno`
  * **SHA-256**：`2c132f6be7d33439a4926d044901478baa0ca9d12e2d8af2142712e892e1494e`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Web/malicious_samples/raw_archives/CleanJS-Numeric-HTMLSmuggling_2c132f6be7d3_2c132f6be7d33439a4926d044901478baa0ca9d12e2d8af2142712e892e1494e.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Web/malicious_samples/payloads/CleanJS-Numeric-HTMLSmuggling_2c132f6be7d33439.html`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：工程风格文件伪装与 HTTP/HTTPS 宿主上下文校验

* **行为序列与强迫交互**：
  1. 攻击者以常见办公模板与财务归档风格文件名（如原档案记录的 `Berlin_Template_Daily_40.html`）批量投递约 `195 KB` 的多态 HTML 载体，规避针对可执行文件的传统投递拦截。
  2. 本地实样全文仅包含 `<html><head><script>...</script></head></html>`，无任何可见页面正文或表单界面。脚本入口 `bindChannelPending()` 首先尝试调用 `FileSystemObject` 清理本地落地副本路径，并立即检测 `document.location.href` 是否包含 `http://` 或 `https://`；若并非经由远程 Web/HTA 上下文加载，则直接将窗口移至屏幕外 `(-10000, -10000)` 并关闭退出，以此对抗离线沙箱与本地双击静态审查。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体诱骗话术（本地 HTML 实样零 `<body>` 内容，不向用户展示可见欺骗界面；`Berlin_Template_Daily_40.html` 类办公模板名来自外部归档元数据）。

#### 阶段 2：宿主环境调整、反沙箱排查与钱包目标快速分流

* **行为序列与强迫交互**：
  1. 脚本通过 `WScript.Shell` 修改当前用户的 Internet Explorer 脚本执行上限注册表项（`MaxScriptStatements = 10000000`），避免大规模字符串解码与资产遍历被宿主脚本超时机制中断。
  2. 通过环境变量与系统信息检查排除特定分析环境标识（`AZURE-PC`、`Bruno`），并经 WMI（`root\SecurityCenter2`、`Win32_Process`）枚举杀毒软件与终端防护进程，重点识别 `Falcon` / `csfalconservice`。
  3. 同步核查系统目录中是否存在 `Ledger Live`、`Ledger Wallet`、`@trezor`、`atomic`、`Exodus`、`Guarda`、`KeepKey`、`BitBox02` 等加密资产桌面客户端；一旦命中，即在静态逻辑分支中直接转向调用 `mshta.exe` 访问 `hxxps://magnusworkspace[.]com` 并隐藏关闭当前窗口。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（全程静默执行环境与资产排查）。

#### 阶段 3：多浏览器加密扩展指纹采集与计划任务持久化

* **行为序列与强迫交互**：
  1. 若未触发快速分流分支，脚本依次遍历 Chrome、Edge、Opera、Brave、Vivaldi、Yandex 等浏览器本地配置路径及多个配置文件目录，统计已安装的数十种加密钱包与签名扩展标识，并采集硬件编号、操作系统版本、杀软名称、用户名与域环境信息。
  2. 借助 `Schedule.Service` COM 对象在根任务目录注册带 `CCleanerTaskID` 前缀的定时任务（间隔 `30` 分钟、持续 `760` 天，并按是否检测到 `Falcon` 切换 `cmd.exe`、`SyncAppvPublishingServer.vbs` 或 `conhost.exe` 拉起远端 `mshta.exe` 任务）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：C2 心跳注册与二阶段模块动态调度（含静态分析边界）

* **行为序列与强迫交互**：
  1. 脚本将主机指纹与加密钱包排查摘要拼装为 `connect?hwid=...&ledger=...&wallets=...&exts=...` 请求，经 `WinHttp.WinHttpRequest.5.1` 向 `hxxps://ccleaner[.]gl` 发起通信；获取认证令牌后轮询 `getUpdates` 接口接收后续指令（涵盖 `getModule?name=` 下载压缩/脚本模块、`approveUpdate?id=` 状态回传、本地释放执行 `.exe` 或 `pythontest.exe` 驱动 `run.py`，以及可移动磁盘 `.lnk` 快捷方式传播分支）。
  2. 静态分析边界说明：上述完整行为均经对本地实样内 `986` 处 `bindState(...)` 数值密文做静态算数还原确认；由于远端服务器 `ccleaner[.]gl` 与 `magnusworkspace[.]com` 返回的二阶段可执行负载未随单文件样本落盘，后续盗窃或远控具体载荷形态属于静态边界之外。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **反熵值语义化驼峰命名与死代码控制流平坦化**：
  * 样本刻意摒弃 `_0x4a2f` 式传统十六进制乱码，转而使用 `onUserExternal`、`bindChannelPending`、`decodeServiceUser`、`connectionBackup` 等类工程前端标识符，并向每个函数注入恒假条件分支（如 `if (!true)` 与 `enableCache: false` 判定）及 `_order` / `switch` 状态机平坦化结构，削弱基于字符熵值与符号形态的静态检测。
* **逐样本漂移数值密码表与运行时 `window` 属性初始化**：
  * 核心解码器 `bindState` 利用样本专属常量 `writeInstance = 235` 与 `onChannelCached = 120`，按字符索引迭代计算 `(writeInstance ^ i ^ (onChannelCached + i) ^ (writeInstance ^ onChannelCached) << 5 ^ writeInstance + i) & 2047` 并与整数数组异或，将所有 API 名称、注册表键、钱包路径、扩展 ID 及 C2 域名从明文中完全剥离（对比同集群变体 `61a30c95` 的常量 `198/119`，生成器为每份样本独立重随机化密钥与标识符）：
```javascript
// 提取自本地实样首尾的非运行态结构摘要（脱敏展示解码机理）
var bindState = function () {
  var writeInstance = 235, onChannelCached = 120;
  return function (streamRemote) {
    var decodeServiceUser = String(streamRemote).split(",");
    var connectionBackup = "";
    for (var i = 0; i < decodeServiceUser.length; i++) {
      var searchView = (writeInstance ^ i ^ onChannelCached + i ^ (writeInstance ^ onChannelCached) << 5 ^ writeInstance + i) & 2047;
      connectionBackup += String.fromCharCode(+decodeServiceUser[i] ^ searchView);
    }
    return connectionBackup;
  };
}();
// 尾段动态初始化全局状态键（静态还原依次对应 ledger/wallets/reason/jwt/baseDomain/taskID）并启动主入口
window[bindState("628,634,634,634,633,625")] = "";
window[bindState("623,638,626,625,633,631,625")] = "";
...
onUserExternal["bindChannelPending"]();
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原样本归档记录及本地落盘实样静态解混淆分析整理）。
* **真实下载样本**：
  * **来源池与元数据**：`live_malwarebazaar` · 家族 `CleanJS-Numeric-HTMLSmuggling` · 原档案关联文件名 `Berlin_Template_Daily_40.html`（首次捕获 `2026-05-27`）
  * **SHA-256**：`2c132f6be7d33439a4926d044901478baa0ca9d12e2d8af2142712e892e1494e`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Web/malicious_samples/raw_archives/CleanJS-Numeric-HTMLSmuggling_2c132f6be7d3_2c132f6be7d33439a4926d044901478baa0ca9d12e2d8af2142712e892e1494e.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Web/malicious_samples/payloads/CleanJS-Numeric-HTMLSmuggling_2c132f6be7d33439.html`
  * **本地历史归档路径**：[2c132f6be7d33439a4926d044901478baa0ca9d12e2d8af2142712e892e1494e.html](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/2c132f6be7d33439/2c132f6be7d33439a4926d044901478baa0ca9d12e2d8af2142712e892e1494e.html)

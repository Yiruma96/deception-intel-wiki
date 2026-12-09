# [事件] OSX-UpdateAgent伪装正规软件安装向导诱导执行多阶段木马

* **攻击类型**：高危权限诱导 · 仿冒正规应用安装包、滥用 Apple 公证与安装后脚本绕过 Gatekeeper
* **活跃时间与地区**：2020 年 9 月（初期窃密版本）至 2021 年 10 月（多阶段投放战役，2022 年 2 月微软公开披露） · 全球范围针对 macOS 终端用户 · 原文未披露具体感染数量与涉案金额
* **涉事软件与样本**：
  * **恶意家族**：`OSX/UpdateAgent`（又名 `Silver Toucan` / `WizardUpdate`；微软检出：`Trojan:MacOS/UpdateAgent.A/.B`、`Behavior:MacOS/UpdateAgent.B`、`Trojan:MacOS/Agent.A`），二阶段投放持久化广告软件 `Adload`（`Adware:MacOS/Adload.A`）
  * **伪装应用与载体包名**：仿冒视频应用、支持代理及常见工具，包括 `WebVideoPlayer.pkg`（`/Applications/WebVideoPlayer.app/Contents/MacOS/WebVideoPlayer`，所含有效签名证书已于 2021 年 10 月被苹果吊销）、`HelperModule.zip`、`WizardUpdate.zip`、`SetupUpdateAgent.zip`、`ConsoleSoftwareUpdateAgent.zip`、`OptimizerProcotolStatus.zip`、`ModuleAgent.zip`、`ProtocolStatus.zip`、`BundleAgent.zip`、`GuideServices.zip`、`setup.zip`
  * **本地驻留路径**：`/Library/Application Support/Helper/HelperModule`、`/Library/Application Support/WebVideoPlayer/WebVideoPlayerAgent`、`/Library/Application Support/McSnip/McSnipAgent`、`~/Library/Application Support/Quest/QuestBarStatusAgent`、`~/Library/Application Support/SubVideoTube/SubVideoTubeStatusAgent`
  * **公有云分发基础设施（Amazon S3 / CloudFront，经微软通报后已由 AWS 下线）**：
    * `hxxps://d35ep4bg5x8d5j[.]cloudfront[.]net/pkg`、`hxxps://d7rp2fva69arq[.]cloudfront[.]net/pkg`、`hxxps://daqi268hfl8ov[.]cloudfront[.]net/pkg`、`hxxps://events[.]optimizerservices[.]com/pkg`
    * `hxxps://ekogidekinvgwyzmeydw[.]s3[.]amazonaws[.]com/OptimizerProcotolStatus[.]zip`、`hxxps://lnzjvpeyarvvvtljxsws[.]s3[.]amazonaws[.]com/ConsoleSoftwareUpdateAgent[.]zip`、`hxxps://qqirhvehhnvuemxezfxc[.]s3[.]amazonaws[.]com/ModuleAgent[.]zip`、`hxxps://dpqsxofvslaxjaiyjdok[.]s3[.]amazonaws[.]com/ProtocolStatus[.]zip`、`hxxps://oldbrlauserz[.]s3[.]amazonaws[.]com/setup[.]zip`、`hxxps://grxqorfazgqbmzeetpus[.]s3[.]amazonaws[.]com/SetupUpdateAgent[.]zip`、`hxxps://phdhrhdsp[.]s3[.]amazonaws[.]com/setup[.]zip`、`hxxps://xyxeaxtugahkwrcvbzsw[.]s3[.]amazonaws[.]com/BundleAgent[.]zip`、`hxxps://tnkdcxekehzpnpvimdwquzwzgpehlnwgizrlmzev[.]s3[.]amazonaws[.]com/HelperModule[.]zip`、`hxxps://svapnilpkasjmwtygfstkhsdfrraa[.]s3[.]amazonaws[.]com/WizardUpdate[.]zip` 及 `[.]s3[.]amazonaws[.]com/GuideServices[.]zip`
  * **SHA-256 哈希清单（微软披露共 42 枚关联样本）**：`1966d64e9a324428dec7b41aca852034cbe615be1179ccb256cf54a3e3e242ee`、`ef23a1870d84e164a4234074251205190a5dfda9f465c8eee6c7e0d6878c2b05`、`519339e67b1d421d51a0f096e80a57083892bac8bb16c7e4db360bb0fda3cb11`、`cc2f246dda46b17e9302242879788aa114ee64327c8de43ef2b9ab56e8fb57b2`、`5c1704367332a659f6e10d55d08a3e0ab1bd26aa97654365dc82575356c80502`、`c60e210f73d5335f57f367bd7e166ff4c17f1073fd331370eb63342ab1c82238`、`f01dec606db8f66489660615c777113f9b1180a09db2f5d19fb5bca7ba3c28c7`、`4f1399e81571a1fa1dc822b468453122f89ac323e489f57487f6b174940e9c2e`、`9863bc1917af1622fdeebb3bcde3f7bebabcb6ef13eae7b571c8a8784d708d57`、`a1fba0bb0f52f25267c38257545834a70b82dbc98863aee01865a2661f814723`、`81cfa53222fa473d91e2a7d3a9591470480d17535d49d91a1d4a7836ec943d3a`、`78b4478cd3f91c42333561abb9b09730a88154084947182b2ec969995b25ad78`、`91824c6a36ef60881b4f502102b0c068c8a3acd4bceb86eb4ffd1043f7990763`、`86b45b861a8f0855c97cc38d2be341cc76b4bc1854c0b42bdca573b39da026ac`、`84ff961552abd742cc2393dde20b7b3b7b2cfb0019c80a02ac24de6d5fcc0db4`、`0ee6c8fd43c03e8dc7ea081dfa428f22209ed658f4ae358b867de02030cfc69b`、`443b6173ddfbcc3f19d69f60a1e5d72d68d28b7323fe2953d051b32b4171aa9a`、`409f1b4aeb598d701f6f0ed3b49378422c860871536425f7835ed671ba4dd908`、`77f084b5fc81c9c885a9b1683a12224642072f884df9e235b78941a1ad69b80d`、`cbabbbb270350d07444984aa0ce1bb47078370603229a3f03a431d6b7a815820`、`053fbb833ac1287d21ae96b91d9f5a9cfdd553bc41f9929521d4043e91e96a98`、`29e3d46867caddde8bb429ca578dd04e5d7112dd730cd69448e5fb54017a2e30`、`356d429187716b9d5562fe6eee35ea60b252f1845724b0a7b740fbddec73350f`、`a98ecd8f482617670aaa7a5fd892caac2cfd7c3d2abb8e5c93d74c344fc5879c`、`c94760fe237da5786464ec250eadf6f7f687a3e7d1a47e0407811a586c6cb0fc`、`eb71d15308bfcc00f1b80bedbe1c73f1d9e96fd55c86cf420f1f4147f1604f67`、`0c08992841d5a97e617e72ade0c992f8e8f0abc9265bdca6e09e4a3cb7cb4754`、`738822e109f1b14413ee4af8d3d5b2219293ea1a387790f207d937ca11590a14`、`0d9f861fe4910af8299ac3cb109646677049fa9f3188f52065a47e268438b107`、`a586ef06ab8dd6ad1df77b940028becd336a5764caf097103333975a637c51fa`、`73a465170feed88048dbc0519fbd880aca6809659e011a5a171afd31fa05dc0b`、`d5c808926000bacb67ad2ccc4958b2896ea562f27c0e4fc4d592c5550e39a741`、`7067e6a69a8f5fdbabfb00d03320cfc2f3584a83304cbeeca7e8edc3d57bbbd4`、`939cebc99a50989ffbdbb2a6727b914fc9b2382589b4075a9fd3857e99a8c92a`、`c5017798275f054ae96c69f5dd0b378924c6504a70c399279bbf7f33d990d45b`、`57d46205a5a1a5d6818ecd470b61a44aba0d935f256265f5a26d3ce791038fb4`、`e8d4be891c518898dd3ccdff4809895ed21558d90d415cee868bebdab2da7397`、`9f1989a04936cd8de9f5f4cb1f5f573c1871b63737b42d18ac4fa337b089cbdc`、`b55c806367946a70d619f25e836b6883a36c9ad22d694a173866b57dfe8b29c9`、`e46b09b270552c7de1311a8b24e3fcc32c8db220c03ca0d8db05e08c76e536f1`、`f9842e31ed16fe0173875c38a41ed3a766041350b4efcd09da62718557ca3033`、`bad5dc1dd6ff19f9fb1af853a8989c1b0fdfeaa4c588443607de03fccf0e21c9`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：网页广告弹窗与路过式下载引流

* **行为序列与强迫交互**：
  1. 受害者在浏览网页时遭遇路过式下载（drive-by download）或伪装广告弹窗，页面冒充视频播放器（如 `WebVideoPlayer`）、系统辅助组件（`HelperModule`）或办公支持代理等正规软件诱导点击下载。
* **真实诱骗原话 / 界面文案**：原文未披露网页端具体引流话术（报告指出其通过伪装合法视频应用与支持代理实施诱骗）。

#### 阶段 2：依托公有云分发已公证或强伪装的 ZIP / PKG 安装包

* **行为序列与强迫交互**：
  1. 恶意页面从托管在 Amazon S3 与 CloudFront 的存储桶向受害者投递木马化安装包（如 `HelperModule.zip` 或 `WebVideoPlayer.pkg`）。
  2. 依据 Confiant 与微软的分析，攻击者采用“良性应用壳 + 恶意安装后脚本（`postinstall`）”的方式打包标准 Apple `.pkg` 安装器（如 `WebVideoPlayer.pkg`），从而成功通过 Apple 公证（Notarization）审查并附带有效签名证书，降低端侧拦截与用户疑心。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 安装包以标准苹果 `.pkg` 安装向导或正规软件更新组件形态出现，利用良性应用外壳与苹果公证背书消除用户对未知来源软件的戒备。

#### 阶段 3：安装向导授权触发权限复用与 Gatekeeper 隔离剥离

* **行为序列与强迫交互**：
  1. **标准向导授信**：受害者在 macOS 标准安装向导界面完成点击授权后，`WebVideoPlayer.pkg` 的 `postinstall` 脚本静默启动，扫描本地用户配置文件以枚举现有用户 ID 与权限组，利用用户已有权限执行后续高危操作（2021 年 10 月新变体进一步具备修改 `sudoers` 列表的能力，从而免除后续高权限提权弹窗）。
  2. **Gatekeeper 绕过与隔离数据库探测**：木马调用 `sqlite3` 查询系统 `Quarantine Events` 数据库中的 `LSQuarantineDataURLString` 字段以核验下载包是否被标记隔离属性，随即利用 `xattr` 剥离落地文件与二阶段载荷的 `com.apple.quarantine` 属性，彻底阻止系统弹出 `"it is from an unidentified developer"`（“来自身份不明的开发者”）警告框。
* **真实诱骗原话 / 界面文案**：原文未披露安装向导内具体文案（其直接复用 macOS 标准 `.pkg` 安装界面交互，并通过剥离隔离属性消除系统拦截提示）。

![阶段 3 实景（报告原图）：Microsoft 披露的 UpdateAgent 2020-2021 五阶段能力演化与权限绕过链路图](../../assets/report_screenshots/p1_perm/www-microsoft-com-e5833026f6_0ac4009f.png)

#### 阶段 4：系统侦察、公有云二阶段投递、持久化与痕迹清理

* **行为序列与强迫交互**：
  1. 木马驻留 `/Library/Application Support/Helper/HelperModule` 或 `/Library/Application Support/WebVideoPlayer/WebVideoPlayerAgent` 后，采集系统版本、产品名称、`System_profile` 及 `SPHardwaretype` 等软硬件指纹，通过 `curl`（带 `--connect-timeout 900 -L` 参数）以心跳包形式回传 C2。
  2. 随后从 CloudFront/S3 实例拉取二阶段 `.dmg` 或 `.zip` 载荷，移除隔离属性并挂载解压至临时目录，赋予可执行权限后启动；同时利用 `PlistBuddy` 在 `LaunchAgent`（早期/部分变体）或需管理员权限的 `LaunchDaemon`（2021 年 8 月起）写入自启 `.plist`。
  3. 最终落地 `Adload` 广告劫持组件——通过安装本地 Web 代理实施中间人（PiTM）流量劫持，篡改搜索引擎结果并向网页注入广告，同时保留后门拉取更多载荷的能力；任务完成后，UpdateAgent 主动删除临时文件夹、二阶段安装包与相关痕迹以反溯源。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Apple 公证绕过与安装后脚本投递（Confiant / SentinelOne / Microsoft）**：
  * `WebVideoPlayer.pkg` 采用“良性壳 + 恶意 `postinstall` 脚本”策略获取苹果公证；2021 年 10 月后苹果吊销了涉事证书，AWS 亦下线了相关 S3/CloudFront 恶意 URL。
* **持久化与痕迹清理机制**：
  * 借助系统自带 `PlistBuddy` 动态向 `.plist` 添加参数构建 `LaunchAgent`/`LaunchDaemon` 自启项，避免静态硬编码引发告警；并可修改 `sudoers` 规避提权认证提示，执行完毕后删除二次下载的 `.dmg`/`.zip` 及临时目录。
* **微软 365 Defender 威胁狩猎（KQL）检测特征**：

```kql
// 1. 检测针对特定载荷目录移除隔离属性的 xattr 调用
DeviceProcessEvents
| where FileName has "xattr" and (ProcessCommandLine has "-rc Library/Application Support/WebVideoPlayer/WebVideoPlayerAgent" or ProcessCommandLine has "-r -d /Library/Application Support/Helper/HelperModule")

// 2. 检测通过 sqlite3 枚举 Quarantine Events 数据库
DeviceProcessEvents
| where FileName has "sqlite3" and ProcessCommandLine has "WebVideoPlayer.pkg"

// 3. 检测 UpdateAgent 特征性的 curl 超时与重定向参数
DeviceProcessEvents
| where FileName has "curl" and ProcessCommandLine has "--connect-timeout 900 -L"
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [The evolution of a Mac trojan: UpdateAgent's progression - Microsoft Security Blog](https://www.microsoft.com/en-us/security/blog/2022/02/02/the-evolution-of-a-mac-trojan-updateagents-progression)
  * [Top 10 macOS Malware Discoveries in 2021 - SentinelOne](https://www.sentinelone.com/blog/top-10-macos-malware-discoveries-in-2021-a-guide-to-prevention-detection)
* 本地真实样本总库归档（SHA-256 `409f1b4aeb598d701f6f0ed3b49378422c860871536425f7835ed671ba4dd908`）：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/Unknown_409f1b4aeb598d701f6f0ed3b49378422c860871536425f7835ed671ba4dd908.zip`
* 本地真实样本总库归档（SHA-256 `7067e6a69a8f5fdbabfb00d03320cfc2f3584a83304cbeeca7e8edc3d57bbbd4`）：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/Unknown_7067e6a69a8f5fdbabfb00d03320cfc2f3584a83304cbeeca7e8edc3d57bbbd4.zip`
* 本地真实样本总库归档（SHA-256 `5c1704367332a659f6e10d55d08a3e0ab1bd26aa97654365dc82575356c80502`）：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/Unknown_5c1704367332a659f6e10d55d08a3e0ab1bd26aa97654365dc82575356c80502.zip`
* 本地真实样本总库归档（SHA-256 `939cebc99a50989ffbdbb2a6727b914fc9b2382589b4075a9fd3857e99a8c92a`）：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/Unknown_939cebc99a50989ffbdbb2a6727b914fc9b2382589b4075a9fd3857e99a8c92a.zip`
* 本地真实样本总库归档（SHA-256 `a98ecd8f482617670aaa7a5fd892caac2cfd7c3d2abb8e5c93d74c344fc5879c`）：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/Unknown_a98ecd8f482617670aaa7a5fd892caac2cfd7c3d2abb8e5c93d74c344fc5879c.zip`
* 本地真实样本总库归档（SHA-256 `c5017798275f054ae96c69f5dd0b378924c6504a70c399279bbf7f33d990d45b`）：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/Unknown_c5017798275f054ae96c69f5dd0b378924c6504a70c399279bbf7f33d990d45b.zip`

# [APT] WyrmSpy与DragonEgg APT41仿冒系统通知与聊天应用安卓监控

* **攻击类型**：APT 移动间谍监控与高危权限诱导（由高威胁国家背景组织 APT41 投放的双家族 Android 间谍软件，伪装默认系统通知应用、输入法及 Telegram 等聊天工具诱导侧载授权，结合后置动态加载模块与本地提权工具窃取隐私）
* **活跃时间与地区**：`WyrmSpy` 样本最早于 2017 年进入 Lookout Security Graph（早期样本编译打包于 2017 年 3–7 月，对应基础设施活跃于 2015 年底至 2020 年 8 月，2020 年 10 月首次披露给订阅客户）；`DragonEgg` 最早于 2021 年初被检出（2021 年 1 月初次披露），最新样本截至 2023 年 4 月，Lookout 于 2023 年 7 月 19 日公开披露归因报告 · 目标覆盖中国周边及亚太/全球多个国家与地区的政企及个人目标（美国司法部起诉书披露 APT41 曾渗透美国、澳大利亚、日本、印度、韩国、新加坡、台湾地区及香港地区超过 100 家公私机构与个人） · 报告共披露 `WyrmSpy` 25 个以上去重 SHA-1 样本与 `DragonEgg` 5 个去重 SHA-1 样本，Google 确认 Google Play 商店中未发现携带该恶意代码的应用
* **涉事软件与样本**：
  * **威胁组织与关联实体**：`APT41`（又称 `Double Dragon`、`BARIUM`、`Winnti`），美国司法部起诉书点名 5 名涉案人员，其中 3 人（蒋立志 / Jiang Lizhi、钱川 / Qian Chuan、付强 / Fu Qiang）公开关联成都四零四网络科技有限公司（Chengdu 404 Network Technology Co., Ltd.）
  * **恶意家族与伪装载体**：
    * `WyrmSpy`：早期主要伪装为用于向用户展示通知的默认 Android 系统应用；后续变体进一步伪装为成人视频内容应用、「百度外卖」（Baidu Waimai）外卖平台及 Adobe Flash
    * `DragonEgg`：伪装为第三方 Android 键盘（输入法）及 Telegram 等即时通讯应用（采用木马化改造的完整功能聊天应用掩人耳目）
  * **共同关联与关键组件**：两大家族共享部分重叠的 Android 签名证书；`WyrmSpy` 集成 `KingRoot`、`IovyRoot`/`IvyRoot` 等提权工具并尝试下载针对特定机型的 root 二进制文件，通过 `ManifestFile.json` 解析指令；`DragonEgg` 借助二次载荷 `smallmload.jar`（内含 `mDownloader` 等类）下载被称为「取证程序（T1 版）」（`"forensics program (T1 version)"`）的第三阶段模块
  * **C2 基础设施与归因域名/IP**：
    * `WyrmSpy`：`121.42.149[.]52`（2015 年底至 2017 年底解析为 APT41 域名 `umisen[.]com` 及其子域 `vpn2.umisen[.]com`；2015–2016 年 WHOIS 注册人为蒋立志，注册邮箱 `huliwahaha@gmail[.]com`）、`update.umisen[.]com`、`116.205.4[.]18`、`dns.win10micros0ft[.]com`、`www.andropwn[.]xyz`
    * `DragonEgg`：`118.193.39[.]165`、`121.201.109[.]98`、`103.43.17[.]99`、`alxc.tbtianyan[.]com`、`yxwasec[.]com`、`smiss.imwork[.]net`、`huaxin-bantian.duckdns[.]org`
  * **WyrmSpy 样本 SHA-1 哈希（Lookout 披露去重汇总）**：
    * `92ddbe438c8c8c1ef82fa5bb02e526db10829736`、`0b4a9a3f167178054ef9f9a97463cbe31f078c2f`、`d713b8b0f3764157cc18d5dc1cb0f9c558067728`、`589d88093dad377d46f34415a7f9df11d65b81ed`、`ab560af6bafff8f58ea5bc53c0391501415aed14`、`5891fa6a3a8232192ebd57a171bad29f53c7598c`、`4405af38c4a6b6130fcf242a11b0ce7963a1be28`、`5c16637848d6f1eb4aa6c5b2a4928a1144cd2113`、`2fbd56b1f3859c6d03dec47f8fcee7e37dc303a1`、`085191fb59d3933f8447610126600754b35697d4`、`d634a548973c7931e224a41201be0a273d561cff`、`971f4cd569ad9f84e654b62bffdba3a4aa21d4e9`、`331acbdd270acecfa80bc7b4e37629611593de0a`、`215847e4c41144365b94cb924d969dbc5e69052b`、`cc351ffbe748b1db43de6dcd40934fe23986e753`、`85ca8cd21d70668bd2aab9c53163f5e03a0e1a8b`、`6dd20f7b9ccbd961d155fff78452303a54714841`、`d02f548d354adff645318de6edc45dff23170241`、`2438069c43771f0011da2f22b57b8336aaa7562c`、`5c2fc57609ee28753b78a0f33ba7519fc9fbb6f8`、`53c745956c3501d1daf232aeea5edfb52168c6b4`、`dfff9ae245cc0beed8fdf409c00ec758d7d2678f`、`517ec909bc9e308b44d59dfd144188d1e23f57bc`、`232b868e36f064b4151e4386835642fc8bf07e0b`、`9b6297825a6c00b3af16748684d4de551cc7be75`、`e514042565ffb2811f780227fee5ed5683925d49`、`17e6bbed5e43ec5b8d2821e0145da7ee32a58ea6`、`58cda5e4607557d79bc5e36764b577f17e77af49`、`a9d2f59b8457c6998b654054084b102adfcf3306`
  * **DragonEgg 样本 SHA-1 哈希（Lookout 披露去重汇总）**：
    * `b456a61a3e0ac6073a716b06293a3295a261de56`、`209567f4f28c5c8abcbe56d789e558aa64239534`、`cab70e99516a36ab0f0d3851375adf0740f4bd5e`、`81762cfae0bd5585e8c0c86e4fdbbe47d2dd614a`、`fbda76a2c2834f89d642a72c24b1988a1f56e4b8`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：社会工程学定向投放与高频日常应用/系统组件伪装

* **行为序列与强迫交互**：
  1. 由于 Google 确认 Google Play 官方商店从未上架过携带 `WyrmSpy` 或 `DragonEgg` 的应用，Lookout 评估攻击者主要通过社会工程学活动（如定向链接或非官方第三方渠道）将恶意 APK 投递给目标受害者，诱导其完成侧载安装。
  2. `WyrmSpy` 针对不同目标场景定制诱饵包装：最早且最主要的变体伪装为用于向用户展示系统通知的 Android 默认系统应用；后续变体则伪装为成人视频内容软件、「百度外卖」（Baidu Waimai）外卖平台或 Adobe Flash 更新包。
  3. `DragonEgg` 则伪装为第三方 Android 键盘输入法，或将恶意代码植入完整可用的 `Telegram` 等即时通讯应用中，以“木马化正版聊天工具”的形态降低受害者及安全分析人员的警觉。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：借日常应用业务合理性诱导授予全量敏感权限

* **行为序列与强迫交互**：
  1. 目标完成侧载并启动恶意应用后，`WyrmSpy` 与 `DragonEgg` 均会向受害者申请覆盖范围极广的敏感设备权限。
  2. 其中，`DragonEgg` 刻意借助 `Telegram` 等大型即时通讯软件本身就需频繁访问通讯录、短信、存储、定位、麦克风与相机的合理业务预期，在应用运行期悄然索取大量敏感权限，使受害者在正常使用聊天功能的过程中无感放行所有授权，同时其核心监控逻辑并不直接出现在主 APK 中以规避静态审查。
  3. `WyrmSpy` 同样会在首阶段主包中预先申请远超其显性代码实际用途的权限（包括短信读写、录音等），为后续下发的扩展窃密模块铺平权限通路。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：安装后动态拉取多阶段插件与本地提权绕过防护

* **行为序列与强迫交互**：
  1. **模块化载荷解耦下载**：两大家族均将真正的恶意监控逻辑隐藏在安装后才加载的附加模块中。`DragonEgg` 启动后立即从 C2 基础设施或 APK 内置压缩文件获取并加载名为 `smallmload.jar` 的二阶段载荷，再由 `smallmload` 类通过 MD5 校验与下载器（`mDownloader`）拉取被称为「取证程序（T1 版）」的第三阶段核心监控模块。
  2. **本地提权与关闭 SELinux**：`WyrmSpy` 启动后自动创建并填充本地配置文件，若设备尚未 root，便尝试调用内置的 `KingRoot` 或 `IovyRoot`/`IvyRoot` 等公开提权工具获取设备最高权限，并可在适配的 Android 版本上直接关闭 `SELinux` 以突破系统沙箱访问受限数据；若内置提权工具失效或缺失，木马会将受害设备的型号与内核版本上报 C2，请求下发适配该特定机型的额外 root 二进制文件。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：解析下发指令并持续窃取位置、照片、短信与环境录音

* **行为序列与强迫交互**：
  1. `WyrmSpy` 在启动及运行期间持续与 C2 通信，获取并解析名为 `ManifestFile.json` 的控制配置文件（其中规定 C2 心跳回连周期、待上传与待下载文件清单、以及待执行的 Shell 命令列表），并根据远端下发指令动态修改本地配置中的开关项（例如将 `"AudioRecord"` 与 `"Files"` 设为 `true` 或 `false`）。
  2. 受控端按指令持续上传设备日志文件、本地存储照片，并集成百度定位库（Baidu Location library）采集高精度地理位置；依托预先获取的高危权限与二次载荷，具备读写短信及录制设备音频的能力。
  3. `DragonEgg` 借助 `smallmload.jar` 及第三阶段「T1 取证程序」，可全面采集并外传受害设备通讯录、短信内容、外部存储文件、设备位置、麦克风环境录音及摄像头拍摄照片。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **模块化三阶段加载与开发者日志指纹（`DragonEgg`）**：
  * 主 APK 仅保留常规聊天或输入法功能与过度权限声明，回避直接暴露间谍代码；
  * 二阶段加载器 `smallmload.jar` 内置 `mDownloader` 类（含中英文混合代码注释与调试日志），检查并校验更新核心版本文件的 MD5 哈希；
  * 在 `DragonEgg` 的运行日志中，开发者将第三阶段获取的间谍模块直接称为 `"forensics program (T1 version)"`（取证程序 T1 版），Lookout 指出将监控工具命名为「取证程序」而非 `"trojan"` 等黑产术语，符合中文安全开发或防务相关软件企业的代码命名习惯。
* **硬编码归因链与配置驱动架构（`WyrmSpy`）**：
  * 2017 年 3–7 月打包的 14 个早期 `WyrmSpy` 样本均硬编码 C2 IP `121.42.149[.]52`，该 IP 在 2015 年底至 2017 年底是 `umisen[.]com` 及其子域 `vpn2.umisen[.]com` 的唯一解析地址（属于美国司法部起诉书中披露的 APT41 2014–2020 年攻击基础设施），且 `umisen[.]com` 2015–2016 年 WHOIS 注册信息直指成都 404 涉案人员蒋立志（`huliwahaha@gmail[.]com`）。
  * `WyrmSpy` 部分变体与 `DragonEgg` 存在 Android 签名证书交叉复用（早期引入特定签名证书的 `WyrmSpy` 版本与后续 `DragonEgg` 开发者使用同一证书），证实两者同源。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Lookout: WyrmSpy & DragonEgg Surveillanceware (APT41)](https://www.lookout.com/threat-intelligence/article/wyrmspy-dragonegg-surveillanceware-apt41)

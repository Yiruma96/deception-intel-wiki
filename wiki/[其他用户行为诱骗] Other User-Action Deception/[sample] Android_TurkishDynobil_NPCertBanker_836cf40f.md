# [sample] Android_TurkishDynobil_NPCertBanker_836cf40f（土耳其汽车检测品牌 Dynobil 73620 同源换壳银行木马：南京 NP 管理器证书重签与无障碍/VPN/设备锁架构）

* **攻击类型**：移动银行木马 / 地方知名商业品牌仿冒换壳 × NP Manager 二次加固重签 × 无障碍手势与 VPN/设备管理劫持
* **活跃时间与地区**：2025–2026 年捕获（`MalwareBazaar_Live` 样本池） · 土耳其（针对当地知名二手车检测连锁品牌 `Dynobil 73620` 用户群） · 单包定性指标：`4,660,756` 字节、4 个 DEX、31 项权限声明
* **涉事软件与样本**：伪装品牌 `Dynobil 73620` · 包名 `build.ledear.apk` · 签名证书 `CN=np, OU=np, O=np, L=南京, ST=江苏, C=中国`（中文工具 NP Manager 南京默认签名证书） · 恶意家族 `Turkish-A11yVpnBanker` · 同源对比样本 `İnat TV`（`5e0eb996`，使用 AOSP 密钥） · SHA-256 `836cf40fff80c3041094f3db4a4a296ccab4031ea80f0dbd7467de652c9842df` · 本地样本总库 `样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/raw_archives/Turkish-A11yVpnBanker_836cf40fff80_836cf40fff80c3041094f3db4a4a296ccab4031ea80f0dbd7467de652c9842df.zip` · `样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/Turkish-A11yVpnBanker_836cf40fff80c304.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：地方品牌仿冒投递与换壳重签伪装

* **行为序列与强迫交互**：
  1. 攻击者将土耳其语区活跃银行木马家族 `Turkish-A11yVpnBanker`（与此前仿冒 `İnat TV` 的 `5e0eb996` 样本同源）重新换壳为土耳其知名二手车检测连锁品牌 `Dynobil 73620`（包名 `build.ledear.apk`），面向车辆交易与检测需求群体实施侧载投递。
  2. 为规避基于早期家族哈希或原始 AOSP 测试密钥签名的特征检测，攻击者在换壳后使用中文逆向/加固工具 NP Manager 进行二次重打包与默认证书重签（`CN=np, L=南京, ST=江苏, C=中国`）。
* **真实诱骗原话 / 界面文案**：

> **【应用伪装标识】**
> * 桌面显示名称：`"Dynobil 73620"`（冒用土耳其汽车检测服务品牌名称）

#### 阶段 2：多权限聚合申请与高敏能力激活准备

* **行为序列与强迫交互**：
  1. 应用按 `targetSdk=29` 构建并声明多达 31 项权限，在代码轮廓中同时整合无障碍服务（`a11y=1`）、VPN 服务（`vpn=1`）及设备管理器（Device Admin）能力。
  2. 通过外层品牌服务伪装，诱导受害者在安装启动后陆续批准其运行所需的高敏系统权限（静态未提取到内嵌 HTML 覆写页与明文诱导文本，具体 UI 引导文案受包内条目压缩对抗限制无法静态展开）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：无障碍手势自动操控与后台隐蔽控制

* **行为序列与强迫交互**：
  1. 在 DEX 代码层面，样本命中无障碍节点检索与自动化操作接口，包括 `a11y_find_by_id`（按控件 ID 定位目标节点）、`a11y_find_by_text`（按界面文本定位）、`a11y_window_content`（读取当前窗口全部文本内容）、`a11y_dispatch_gesture`（注入模拟手势滑动/点击）以及 `a11y_global_action`（执行返回、回桌面等全局系统动作）。
  2. 结合 `device_admin_lock` 设备管理员锁屏与防卸载控制能力，木马可在后台静默读取敏感界面信息、自动点按确认或阻断用户进入卸载/安全设置界面。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：VPN 流量管控与银行窃密收割

* **行为序列与强迫交互**：
  1. 依托 `vpn=1` 与同家族银行木马架构，样本具备结合 VPN 服务与无障碍读屏/手势操控的能力，用于在后台截留或配合远端指令实施银行账户窃密与交易劫持。
  2. 由于样本内部不存在明文 HTML 银行覆盖层资产且证书/配置文件受异常压缩方法阻断，静态未观察到独立本地 HTML 登录覆盖页，其远端控制与具体交易收割行为需在动态沙箱中进一步观测。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **跨品牌同源模板与二次重签指纹**：
  * 与同族 `İnat TV`（`5e0eb996`）具备高度一致的 31 项权限、`a11y=1 + vpn=1` 及无障碍+设备锁代码轮廓，仅更换品牌外壳与签名证书（由公开 AOSP 测试密钥切换为 NP Manager 南京默认证书：`Common Name: np, Organizational Unit: np, Organization: np, Locality: 南京, State/Province: 江苏, Country: 中国`）。
* **ZIP 压缩方法对抗（解析器阻断）**：
  * 样本 APK 文件头魔数为 `504b0304`（ZIP/APK），体积 `4,660,756` 字节，共 436 个条目，包含 4 个 DEX 文件（`classes.dex` 636,720 字节、`classes2.dex` 697,468 字节、`classes3.dex` 508,860 字节、`classes4.dex` 3,742,300 字节），无 `.so` 原生库与本地 `.html` 资产。
  * 其中 `AndroidManifest.xml` 条目在 ZIP 目录表中标记了非标准压缩方法编号 `61256`，导致标准 ZIP 解析库报错 `"That compression method is not supported"`，直接阻断常规静态工具对清单权限与组件表的逐条解压核验。
* **关键 DEX 能力特征命中**：
  * 无障碍控制与读屏：`a11y_dispatch_gesture`、`a11y_find_by_id`、`a11y_find_by_text`、`a11y_global_action`、`a11y_window_content`。
  * 持久化与防卸载：`device_admin_lock`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无（本案为 MalwareBazaar 捕获入库二进制实样静态逆向归档）
* **真实下载样本**：
  * SHA-256：`836cf40fff80c3041094f3db4a4a296ccab4031ea80f0dbd7467de652c9842df`
  * 本地样本总库（加密归档包，密码 `infected`）：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/raw_archives/Turkish-A11yVpnBanker_836cf40fff80_836cf40fff80c3041094f3db4a4a296ccab4031ea80f0dbd7467de652c9842df.zip`
  * 本地样本总库（解包 APK）：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/Turkish-A11yVpnBanker_836cf40fff80c304.apk`

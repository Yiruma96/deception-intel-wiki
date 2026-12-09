# [事件] Android 14企业安全新特性（2026-09更新）：6位默认PIN、受管凭据管理器白名单、停用2G防伪基站与屏幕共享应用筛选

* **攻击类型**：高危权限诱导与通信/凭据面防护机制 · 伪基站短信嗅探钓鱼、山寨凭据管理器劫持与屏幕共享/跨资料越权访问对抗（Android 14 企业级安全策略更新）
* **活跃时间与地区**：Android 14（API level 34）发布起持续演进至 2026 年 9 月 18 日文档更新 · 全球范围 Android Enterprise（全托管设备与工作资料）生态
* **涉事软件与样本**：针对性封堵 2G 伪基站（IMSI Catcher）高仿短信钓鱼、非受批准第三方凭据管理器自动填充劫持、个人资料应用越权读取工作资料联系人/来电及超宽带（UWB）近场通信风险；涉及核心系统组件与接口包括 `DevicePolicyManager`、`ContactsContract.Contacts#ENTERPRISE_CONTENT_URI`、`ContactsContract.CommonDataKinds.Phone#ENTERPRISE_CONTENT_URI`、`DISALLOW_ULTRA_WIDEBAND_RADIO`、Credential Manager 及屏幕共享选择器；未关联单一具体恶意家族或本地样本哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：传统 2G 伪基站钓鱼与非受控凭据扩展攻击面

* **行为序列与强迫交互**：
  1. 在面向移动端用户的传统金融与政务钓鱼场景中，攻击者常利用 2G 伪基站（IMSI Catcher）诱导附近手机降级接入 2G 网络，并借此向受害者群发高仿银行或电信运营商官方短号的钓鱼短信，诱骗点击恶意链接或安装涉诈应用。
  2. 在企业与高敏工作场景中，若终端未约束密码与通行密钥管理器的准入范围，攻击者或恶意软件可能诱导用户安装并启用来源不明的第三方凭据管理器扩展，在登录阶段通过自动填充接口截获账号密码与登录凭据。
  3. 此外，若个人资料应用或未受控的无线近场通道（如 UWB）缺乏细粒度策略隔离，工作资料内的联系人信息、来电身份、工作应用截屏以及屏幕共享画面存在向个人侧或外部协作者外泄的风险。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 传统金融钓鱼团伙借 2G 伪基站群发高仿银行与运营商官方短号短信，或在终端侧诱导用户启用未知第三方凭据管理器以截获自动填充凭据。

#### 阶段 2：Android 14 企业级硬件连接、锁屏基线与屏幕共享收紧

* **行为序列与强迫交互**：
  1. **停用 2G 蜂窝连接防伪基站**：Android 14 企业安全特性支持设备管理员强制停用 2G 蜂窝连接，从通信底层堵死黑产利用 2G 伪基站向企业全托管设备或工作设备投递仿冒短号钓鱼短信的传统入口。
  2. **停用超宽带（UWB）无线电**：自 Android 14（API level 34）起，组织所属设备的设备所有者（Device Owner）或资料所有者（Profile Owner）可通过 `DevicePolicyManager.addUserRestriction()` 施加用户限制 `DISALLOW_ULTRA_WIDEBAND_RADIO`，在特定高敏环境中禁用用于近距离高带宽低功耗通信的 UWB 无线电。
  3. **强化锁屏默认口令与屏显隔离**：Android 14 企业版将默认锁屏 PIN 长度基线提升至 6 位；同时支持将工作应用截屏严格隔离保存在工作资料（Work Profile）容器内，并支持系统屏幕共享选择器遵循管理员策略对可选应用范围进行筛选，压缩屏幕共享与投屏过程中的越权窥屏与敏感信息暴露面。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：受管凭据管理器白名单与跨资料联系人访问策略控制

* **行为序列与强迫交互**：
  1. **受管凭据管理器白名单准入**：Android 14 允许企业管理员精细控制工作资料与全托管设备仅可使用经批准的凭据管理器（Credential Manager），阻止未经授权的山寨密码管家接入系统级自动填充与凭据检索流程。
  2. **细粒度跨资料联系人与来电显示（Caller ID）管控**：Android 14 在 `ContactsContract` 中新增 `ContactsContract.Contacts#ENTERPRISE_CONTENT_URI` 与 `ContactsContract.CommonDataKinds.Phone#ENTERPRISE_CONTENT_URI`，配合 `DevicePolicyManager` 的新策略接口 `setManagedProfileContactsAccessPolicy()` / `getManagedProfileContactsAccessPolicy()` 及 `setManagedProfileCallerIdAccessPolicy()` / `getManagedProfileCallerIdAccessPolicy()`，仅允许管理员显式列入白名单的个人资料包（且持有 `READ_CONTACTS` 权限）查询工作资料中的联系人列表与来电身份，替代旧版一刀切的禁用开关。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：端侧基线收敛与高敏场景防护延伸

* **行为序列与强迫交互**：
  1. 通过在设备管理控制面（DPC / EMM）下发禁用 2G、锁定受批准 Credential Manager、限制跨资料联系人可见包名与隔离工作截屏/投屏应用策略，伪基站短信诱导与第三方凭据劫持两条核心诱导面同步被大幅压缩。
  2. 消费端高敏用户与端侧安全基线亦应参照该防护范式：在非必要场景关闭 2G 网络连接以防范伪基站短信钓鱼，并严格审查金融与工作设备上新增或请求设为默认的第三方凭据管理器扩展。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **1. Android 14（API 34）企业版跨资料联系人与来电策略接口（源自 Android Enterprise 官方文档）**
  * **新增企业联系人查询 URI**：
    * `ContactsContract.Contacts#ENTERPRISE_CONTENT_URI`
    * `ContactsContract.CommonDataKinds.Phone#ENTERPRISE_CONTENT_URI`
    * 允许具备 `READ_CONTACTS` 权限的个人资料应用在策略许可时列举工作资料联系人及电话号码。
  * **新增 `DevicePolicyManager` 细粒度包名白名单控制方法**（向后兼容，用于替代已废弃的跨资料禁用方法）：
    * 联系人访问策略：`DevicePolicyManager.setManagedProfileContactsAccessPolicy()` / `getManagedProfileContactsAccessPolicy()`
    * 来电显示策略：`DevicePolicyManager.setManagedProfileCallerIdAccessPolicy()` / `getManagedProfileCallerIdAccessPolicy()`
* **2. 超宽带（UWB）硬件禁用约束**
  * 通过 `DevicePolicyManager.addUserRestriction()` 施加用户级策略常量：`DISALLOW_ULTRA_WIDEBAND_RADIO`，面向组织所属设备禁用短距高带宽 UWB 无线电通信。
* **3. API 废弃迁移清单（Deprecations）**
  * 跨资料日历包策略 `DevicePolicyManager#setCrossProfileCalendarPackages` 与 `getCrossProfileCalendarPackages` 已废弃，日历应用需迁移至 Connected Apps 机制，DPC 应改用 `DevicePolicyManager#setCrossProfilePackages`。
  * 旧版跨资料联系人与来电禁用方法 `setCrossProfileContactsSearchDisabled`、`getCrossProfileContactsSearchDisabled`、`setCrossProfileCallerIdDisabled`、`getCrossProfileCallerIdDisabled` 已废弃，DPC 需迁移至上述 `ManagedProfile...AccessPolicy` 接口。
* **4. 相关企业安全基线条目（源自此前 Android 14 企业新特性归档摘要）**
  * 包含 6 位默认锁屏 PIN 增强、基于管理员白名单的受管 Credential Manager 准入控制、支持停用 2G 蜂窝连接防范伪基站（IMSI Catcher）、工作应用截屏隔离入工作资料容器，以及遵循管理员策略的屏幕共享应用筛选机制。（注：当前所附越南语本地缓存文档重点载明了上述联系人、UWB 与 API 废弃条目。）

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [What's new for enterprise in Android 14 | Android Enterprise](https://developer.android.com/work/versions/android-14?hl=vi)

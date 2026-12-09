# [事件] NDSS（AceDroid）揭示多厂商Android系统框架权限校验不一致导致的越权特权API暴露面

* **攻击类型**：Android 系统框架访问控制不一致与跨厂商特权 API 越权暴露（Access Control Inconsistency & Privilege Escalation）
* **活跃时间与地区**：2018 年 2 月（NDSS Symposium 2018 披露，2018-02-18 至 2018-02-21）· 全球范围；评估覆盖 **5 家厂商**共 **12 个** Android 出厂镜像（Android 5.0.2 至 7.0，单镜像平均 **977,030 LOC**），共发现 **73 处**真实访问控制不一致漏洞（镜像内分析平均检出 **28** 处/镜像，跨镜像归一化将误报从 SimKratos 的均值 **229** 处降至 **13** 处）。团队在真机上复现验证了 **27 处**高危可利用漏洞，厂商（LG、Samsung、Sony 等）已确认并复现超过 **20 处**（含 LG 评级 **2 项 Critical**、Samsung 评级 **3 项 Medium**）。
* **涉事软件与样本**：
  * **研究机构与作者**：普渡大学（Purdue University：Yousra Aafer、Jianjun Huang、Yi Sun、Xiangyu Zhang、Ninghui Li）与 Futurewei Technologies（Chen Tian）。
  * **受测系统镜像（12 个）**：Google Nexus（5.0.2 / 6.0 / 6.0.1）、Samsung S6 Edge（6.0.1）、Samsung Tab S 8.4（6.0.1）、Samsung S7 Edge（7.0）、LG G3（5.0.2）、LG G4（6.0）、HTC M8（5.0.2 / 6.0）、Sony Xperia XA（6.0）、Sony Xperia XZ（7.0）。
  * **核心涉事系统服务与组件**：`PackageManagerService`、`UserManagerService`、`ActivityManagerService`、`WindowManagerService`、`DevicePolicyManager`、`PowerManagerService`、`LocationManagerService`、`ConnectivityManagerService`、`SMSDispatcher` / `SmsStorageMonitor` / `InboundSMSHandler`、`DirEncryptService`、`BluetoothManagerService`、`AudioService`、`MountService`、`PersistentDataBlockService`。
  * **相关权限与限制标识**：`INSTALL_PACKAGE`、`MANAGE_USERS`、`SEND_SMS`、`SEND_RESPOND_VIA_MESSAGE`、`BLUETOOTH_ADMIN`、`com.sonymobile.permission.ENTERPRISE_API`（Normal 级权限），以及用户限制项 `DISALLOW_INSTALL_APPS`、`DISALLOW_SMS`、`DISALLOW_UNINSTALL_APPS`、`DISALLOW_SAFE_BOOT`、`DISALLOW_NETWORK_RESET`。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：零/低高危权限声明伪装落地

* **行为序列与强迫交互**：
  1. 攻击者应用在安装阶段仅申请普通权限（如 `Normal` 级别权限）甚至零危险权限，规避用户对敏感运行时权限弹窗的警觉。
  2. 依托不同 OEM 厂商及不同系统版本对 AOSP 框架深度定制引入的校验裂痕，攻击载荷无需经过用户点击确认即可寻找可直达特权 Sink 的系统服务暴露面。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（重点聚焦无权限弹窗触发的系统框架访问控制绕过）。

---

#### 阶段 2：OEM 定制框架缺陷接口探测与识别

* **行为序列与强迫交互**：
  1. 厂商二次开发常新增公有入口、暴露原生内部私有 API 或注册未受保护的广播接收器，从而破坏原框架的保护一致性（在研究统计中，权限校验缺失占 **28%**、广播接收器不一致占 **19%**、UID 校验占 **16%**、用户权限占 **15%**、用户限制占 **7%**）。
  2. 典型缺陷模式包括：
     * **内部 API 违规公有化**：LG G4（6.0）将原本仅内部使用的 `WindowManagerService` 输入通道与输入过滤（`InputChannel` / `InputFilter`）接口公有暴露且未设任何身份或前台状态校验。
     * **无保护广播接收器身份提升**：Samsung S6 Edge（6.0.1）在 `SMSDispatcher` 新增未受保护的广播入口，在系统服务身份上下文中触发后续发送逻辑；Samsung 与 HTC 在 `SmsStorageMonitor` 新增非受保护广播可修改 `mStorageAvailable` 标志。
     * **逻辑析取导致保护降级**：Sony Xperia XA（6.0）的 `DevicePolicyManager.reboot()` 将系统 UID 校验与仅需 `Normal` 级自定义权限的分支以逻辑「或」连接，使普通应用仅凭普通权限即可触发系统重启/关机（Xperia XZ 7.0 已修正为合取校验）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

#### 阶段 3：绕过用户知情同意的跨进程特权调用

* **行为序列与强迫交互**：
  1. 第三方恶意应用无需弹窗请求 `SEND_SMS`、`MANAGE_USERS` 或系统级签名权限，直接向存在校验遗漏的定制系统服务或非受保护广播发起 Binder IPC 调用。
  2. 在 `SMSDispatcher` 案例中，由于后续的 `SEND_RESPOND_VIA_MESSAGE` 检验发生在系统服务自身进程上下文而非原始调用方，导致高价扣费短信确认防线被直接绕过。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

#### 阶段 4：静默窃密、高额扣费、持久化驻留与拒绝服务

* **行为序列与强迫交互**：
  1. **输入监听与事件注入（LG G4 6.0）**：后台静默监听软键盘点击坐标并注入伪造触摸事件，可用于窃取银行应用密码或触发转账交互。
  2. **高价短信盗发与收信阻断（Samsung S6 Edge 6.0.1 / HTC M8 6.0）**：绕过 `SEND_SMS`、`DISALLOW_SMS` 及资费弹窗静默发送增值短号短信；或置空短信存储可用状态阻断 `InboundSMSHandler` 投递新短信。
  3. **策略篡改与防卸载持久化（Samsung S6/S7 Edge）**：通过未受保护的 `UserManagerService` 入口篡改用户限制，解除 `DISALLOW_SMS` 限制或启用 `DISALLOW_UNINSTALL_APPS` 与 `DISALLOW_SAFE_BOOT` 阻止自身被卸载。
  4. **设备硬件控制与 DoS**：未授权静默启闭蓝牙（LG G4、Samsung S6 Edge）、持久关闭 Wi-Fi/卸载 SD 卡（HTC M8 6.0）、强制关机或重启至恢复模式（Sony Xperia XA 6.0）及篡改防火墙规则等。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **路径敏感访问控制归一化模型（AceDroid 核心分析）**：
  * AceDroid 将复杂多样的显式/隐式框架检查统一建模为 `GrantAccess := [App, User]` 二元组（其中 `App := [Privilege, Ownership, Status]`，`User := [UsrPrivilege, Ownership, Status, Restriction]`），通过沿控制流图（ICFG）与单向等价控制依赖路径合取（`Max` 取强）、多路径析取（`Min` 取弱）消除语法差异带来的误报。
* **框架访问控制语义等价与缺陷对比实例（源码分析）**：
  * **路径合取/析取等价示例**：Samsung S6 Edge（6.0.1）中 `installPackageAsUser()`（合取检查 `INSTALL_PACKAGE`、特权 UID/`INTERACT_ACROSS_USERS*` 及 `DISALLOW_INSTALL_APPS`）与 `installPackageForMDM()`（校验 `Binder.getCallingUid() == 1000` 及 `DISALLOW_INSTALL_APPS`）虽语法不同，归一化后对第三方应用均等价为 `[System] ∧ [Restriction = DISALLOW_INSTALL_APPS]`。
  * **同厂商跨机型签名校验遗漏（`DirEncryptService.getSDCardEncryptionPrefs()`）**：Samsung S6 Edge（6.0.1）校验调用方与平台签名一致后才返回加密配置，而同系统的 Samsung Tab S 8.4（6.0.1）缺失该签名比对分支，直接导致敏感配置暴露：
```java
// Samsung S6 Edge (6.0.1) 含平台签名校验（论文 Listing 4）
Signature[] appSig = getPackageSettings(Binder.getCallingUid()).signatures;
Signature[] platformSig = getPackageSettings(Process.myUid()).signatures;
if (compareSignatures(platformSig, appSig) == 0)
    return restorePrefs;
else return null;
```
  * **隐式状态与权限校验标准范式**：系统服务还需结合进程前台状态（如 `RunningAppProcessInfo.importance == IMPORTANCE_FOREGROUND`）、所有权（`Binder.getCallingUid() == pkgUid`）与多用户隔离（`UserHandle.getUserId(uid) == UserHandle.USER_OWNER` 及 `mUserManager.hasUserRestriction(...)`）共同构成完整防线，定制 ROM 新增入口若遗漏任一维度即形成越权暴露面。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [AceDroid: Normalizing Diverse Android Access Control Checks for Inconsistency Detection - NDSS](https://www.ndss-symposium.org/wp-content/uploads/2018/02/ndss2018_08-1_Aafer_paper.pdf)

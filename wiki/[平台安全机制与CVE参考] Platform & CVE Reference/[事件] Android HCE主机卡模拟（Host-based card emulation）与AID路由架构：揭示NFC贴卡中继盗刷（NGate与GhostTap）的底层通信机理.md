# [事件] Android HCE主机卡模拟（Host-based card emulation）与AID路由架构：揭示NFC贴卡中继盗刷（NGate与GhostTap）的底层通信机理

* **攻击类型**：系统通信架构利用与双端 NFC 中继盗刷底层机理（Android Reader/Writer `IsoDep` 读卡模式 + 主机卡模拟 HCE `HostApduService` 绕过安全元件 SE 转发 APDU）
* **活跃时间与地区**：机制自 Android 4.4 引入并持续演进至 Android 15（官方架构文档于 Android Developers 持续维护；归档追踪日期 2026-11） · 全球范围 Android NFC 设备生态 · 原文为 Android 官方开发架构文档，未披露具体案件发案数、感染量或涉案金额
* **涉事软件与样本**：核心涉及 Android 系统 NFC 框架、`android.nfc.tech.IsoDep`、`android.nfc.cardemulation.HostApduService`、`OffHostApduService`、`RoleManager.ROLE_WALLET`、系统权限 `android.permission.BIND_NFC_SERVICE` 与 `NFC` 权限、ISO/IEC 7816-4 AID 路由表及 `SELECT AID` APDU；关联欺诈手法提及 NGate 与 GhostTap 类贴卡中继盗刷模型；原文未披露具体恶意样本包名、C2 域名或 SHA-256 哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：Android NFC 双模式能力与脱离安全元件（SE）的 HCE 架构基础

* **行为序列与强迫交互**：
  1. 根据 Android Developers《NFC overview》，具备 NFC 硬件的 Android 设备（通常通信距离 `≤ 4 cm`）同时支持两种核心运行模式：**读/写模式（Reader/writer mode）**与**卡模拟模式（Card emulation mode）**；当不依赖 NDEF 格式或需使用自定义协议栈时，应用可通过 `IsoDep` 等技术类以原始字节方式与外部 NFC 卡片或标签交互。
  2. 根据《Host-based card emulation overview》，传统卡模拟由独立硬件安全元件（Secure Element, SE，位于设备独立芯片或 SIM 卡中）完成，NFC 控制器将数据直接路由至 SE，Android 应用完全不参与交易；而自 **Android 4.4** 起引入的**主机卡模拟（HCE）**允许任意拥有 `NFC` 权限的 Android 应用通过继承 `HostApduService` 在宿主 CPU 上模拟非接触式智能卡，NFC 控制器绕过 SE 直接将读卡器报文转发给目标应用 `Service`。
* **真实诱骗原话 / 界面文案**：原文为 Android 官方架构文档，未披露本阶段具体攻击话术。

#### 阶段 2：受害端侧读卡与 APDU 原始字节采集机理（对应中继读卡端）

* **行为序列与强迫交互**：
  1. 结合 NGate / GhostTap 类中继盗刷模型与 Android `IsoDep` 读卡能力：在受害者一端，欺诈应用利用 NFC Reader/Writer 模式引导受害者将实体非接触式银行卡贴近 Android 手机背面。
  2. 恶意读卡端应用通过 `IsoDep` 类直接与实体卡片（基于 NFC-Forum ISO-DEP / ISO/IEC 14443-4 及 ISO/IEC 7816-4 APDU 规范）交换命令与响应 APDU，并将采集到的原始 APDU 报文经网络实时中继至远端同伙设备。
* **真实诱骗原话 / 界面文案**：官方架构文档未披露具体涉诈诱骗原话。

#### 阶段 3：同伙端 HCE AID 路由匹配与后台 `HostApduService` 模拟机理

* **行为序列与强迫交互**：
  1. 在境外或线下 POS/ATM 终端一侧，同伙手机运行实现了 `HostApduService` 的 HCE 应用，并在 XML 配置中注册目标银行卡/支付网络（如 Visa、MasterCard 等）对应的公共 **Application ID（AID，最长 16 字节）**。
  2. NFC 控制器在防冲突与激活阶段自动生成随机 UID 并完成 `RATS`/`ATS` 协商（Nfc-A 106 kbit/s，单一逻辑通道，单次交互建议上限约 `1 KB` / `300 ms` 内完成）；当 POS 终端发送首条 `SELECT AID` APDU 时，NFC 控制器检索路由表（Android 不支持部分 AID 匹配）并将该 APDU 及后续全部 APDU 路由至宿主 CPU 上匹配的 `HostApduService.processCommandApdu()`（若目标 AID 归属 `CATEGORY_PAYMENT`，需设为默认钱包/Android 15+ `RoleManager.ROLE_WALLET` 持有者或前台调用 `setPreferredService`；若归属 `CATEGORY_OTHER`，则可始终保持激活）。
  3. 默认情况下 `android:requireDeviceUnlock="false"`，HCE 服务可在后台无界面静默响应；在 Android 12+（API 31+）目标应用甚至可配置 `requireDeviceScreenOn="false"` 息屏交易（除非设备开启 Android 10+ 的 Secure NFC，或 Android 15+ 默认钱包应用开启 Observe Mode 并通过 `PollingLoopFilter` 进行交易前核验）。
* **真实诱骗原话 / 界面文案**：官方架构文档未披露具体涉诈话术。

#### 阶段 4：HCE 数据来源解耦导致的 APDU 远程代答收割

* **行为序列与强迫交互**：
  1. 根据官方文档“HCE and security”章节的核心安全边界说明：`BIND_NFC_SERVICE` 系统权限仅确保只有 Android 操作系统可以绑定并向 `HostApduService` 递送来自 NFC 控制器的 APDU；但**应用向 NFC 读卡器返回的响应 APDU 数据究竟从何而来，在 HCE 架构设计中是刻意解耦的（intentionally decoupled）**。
  2. 由于 HCE 协议栈并不校验响应 APDU 是在本地安全沙箱生成还是从远端网络实时转回，同伙端的 `processCommandApdu()` 可返回 `null` 并在工作线程等待远端受害者手机从实体银行卡读取的 APDU 应答后，调用 `sendResponseApdu()` 将半双工响应回传至线下 POS 终端，直到另一条 `SELECT AID` 切换服务或链路断开触发 `onDeactivated()`，从而在架构层面完成跨地域实时无卡贴机交易闭环。
* **真实诱骗原话 / 界面文案**：官方架构文档未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **1. `HostApduService` 核心交互骨架（Kotlin，摘自 Android Developers 官方 HCE 文档）**：
  * `processCommandApdu()` 在主线程接收来自 NFC 控制器的半双工命令 APDU；若无法立即返回，可返回 `null` 并在异步线程完成处理（例如中继转发场景下的网络等待）后调用 `sendResponseApdu()` 回传结果；`onDeactivated()` 在切换 AID 或 NFC 链路断开时回调。

```kotlin
class MyHostApduService : HostApduService() {
    override fun processCommandApdu(
        commandApdu: ByteArray,
        extras: Bundle?
    ): ByteArray {
        // ...
    }

    override fun onDeactivated(reason: Int) {
        // ...
    }
}
```

* **2. `AndroidManifest.xml` HCE 服务声明与系统权限绑定**：
  * 必须声明 `android:exported="true"` 与系统级权限 `android.permission.BIND_NFC_SERVICE`，确保仅操作系统可绑定该服务并传递底层 NFC 控制器报文；同时应用需持有 `NFC` 权限。

```xml
<service
    android:name=".MyHostApduService"
    android:exported="true"
    android:permission="android.permission.BIND_NFC_SERVICE">
    <intent-filter>
        <action android:name="android.nfc.cardemulation.action.HOST_APDU_SERVICE"/>
    </intent-filter>
    <meta-data
        android:name="android.nfc.cardemulation.host_apdu_service"
        android:resource="@xml/apduservice"/>
</service>
```

* **3. `apduservice.xml` AID 路由组与解锁/类别配置特征**：
  * `android:requireDeviceUnlock="false"` 允许未解锁状态下直接由后台服务应答 APDU；`android:category="other"` 允许 AID 组在非默认钱包状态下保持常驻激活，而 `android:category="payment"`（Android 12 及以下需配合 `android:apduServiceBanner` 260×96 dp 横幅，Android 13+ 为方形图标）则受默认钱包角色或前台 `setPreferredService` 约束。

```xml
<host-apdu-service
    xmlns:android="http://schemas.android.com/apk/res/android"
    android:description="@string/servicedesc"
    android:requireDeviceUnlock="false">
    <aid-group
        android:description="@string/aiddescription"
        android:category="other">
        <aid-filter android:name="F0010203040506"/>
        <aid-filter android:name="F0394148148100"/>
    </aid-group>
</host-apdu-service>
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Host-based card emulation overview | Connectivity - Android Developers](https://developer.android.com/develop/connectivity/nfc/hce)
  * [NFC overview | Connectivity - Android Developers](https://developer.android.com/develop/connectivity/nfc)

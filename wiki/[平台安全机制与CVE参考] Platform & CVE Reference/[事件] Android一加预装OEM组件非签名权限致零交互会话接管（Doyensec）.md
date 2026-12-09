# [事件] Android一加预装OEM组件非签名权限致零交互会话接管（Doyensec）

* **攻击类型**：OEM 预装系统组件越权（非签名级自定义权限保护导出 `ContentProvider`，导致零交互、零权限弹窗提取账号会话令牌并接管云端账户）
* **活跃时间与地区**：2025 年 12 月 30 日首次向厂商提交高危漏洞报告；2026 年 1 月 6 日厂商确认有效并定级为高危（High）；2026 年 3 月 12 日发放 \$720 赏金；2026 年 9 月 9 日在最新固件 `CPH2691_16.0.10.500(EX01)` 复测仍可提取有效令牌；2026 年 11 月 12 日一加 SRC 确认修复上线；2026 年 11 月 30 日 Doyensec 公开全部技术细节 · 全球 OnePlus 13R 设备（固件共包含 176 个预装 APK 与 1,824 个导出 Activity，经高危权限筛选后覆盖约 350 个导出组件）。
* **涉事软件与样本**：
  * **受影响设备与固件**：OnePlus 13R（测试固件版本 `CPH2691_16.0.10.500(EX01)`；厂商计划自版本 `9.24.1` 起引入签名白名单强制校验）。
  * **涉事预装应用与导出组件**：`com.oneplus.account`，导出内容提供者 `com.heytap.usercenter.op.sdk.OPAccountProvider`（`android:authorities="com.oneplus.account.provider.open"`）。
  * **漏洞权限与关联端点**：自定义非签名级权限 `com.oneplus.account.READ_ACCOUNT_INFO`；涉事云端接口 `https://uc-client-fr.oneplus.com/uc/v1/user-info/update-real-name`（高权限关联上下文包括 `INSTALL_PACKAGES`、`WRITE_SECURE_SETTINGS`、`WRITE_SETTINGS`、`DUMP` 等预装系统能力）。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：低权限伪装应用安装与非签名权限静默声明

* **行为序列与强迫交互**：
  1. 攻击者诱导用户在 OnePlus 13R 设备上安装普通外观的恶意第三方应用。
  2. 该应用在自身 `AndroidManifest.xml` 中仅声明普通网络权限 `android.permission.INTERNET` 与一加自定义权限 `com.oneplus.account.READ_ACCOUNT_INFO`。由于 `READ_ACCOUNT_INFO` 未设置为 `signature` 保护级别，系统在安装与运行期间不会向用户弹出任何危险权限确认框，实现零感知潜伏。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（攻击过程在安装后完全静默，无需前台交互诱导授权）。

#### 阶段 2：零交互跨进程调用预装导出组件

* **行为序列与强迫交互**：
  1. 恶意应用安装后无需任何用户点击或界面跳转，直接在后台通过 Android `ContentResolver` 向预装应用 `com.oneplus.account` 导出的内容提供者 `content://com.oneplus.account.provider.open` 发起跨进程 `call()` 调用。
  2. 调用请求携带指令字符串 `"get_account_oneplus_token"`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：提取未受签名限制的云端会话令牌

* **行为序列与强迫交互**：
  1. 预装组件 `OPAccountProvider` 接收到 `"get_account_oneplus_token"` 指令后，未对调用方应用签名实施有效拦截，在版本区间判定分支之外直接将受害者的已认证 OnePlus Cloud 会话令牌 `oldSecondaryToken` 写入返回 `Bundle` 的 `"token"` 字段中。
  2. 恶意应用直接从返回值中读取明文会话令牌，全程未触发系统隐私提示或用户确认。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：云端身份冒用与账户数据篡改接管

* **行为序列与强迫交互**：
  1. 恶意应用将窃取的 `oldSecondaryToken` 置于 HTTP 请求头 `X-Token` 中（配合请求体签名与加密机制）向一加云端 API（如 `https://uc-client-fr.oneplus.com/uc/v1/user-info/update-real-name`）发起请求。
  2. 在 2026 年 9 月 `CPH2691_16.0.10.500(EX01)` 固件复测中，服务端仍接受该泄露令牌（因区域机制差异未在美欧测试账号上复现最终资料修改），原漏洞可实现受害者 OnePlus 云端账户资料篡改与完整会话接管。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **脆弱导出组件清单配置（`com.oneplus.account`）**：

```xml
<provider
    android:authorities="com.oneplus.account.provider.open"
    android:exported="true"
    android:name="com.heytap.usercenter.op.sdk.OPAccountProvider"
    android:readPermission="com.oneplus.account.READ_ACCOUNT_INFO" />
```

* **服务端组件令牌分发逻辑（反编译核心路径）**：`OPAccountProvider` 对传入的 `command` 参数进行分支判断，在匹配 `"get_account_oneplus_token"` 且未命中特定版本拦截或直接落入 `else` 分支时，将 `oldSecondaryToken` 置入响应 `Bundle` 返回给任意已声明 `READ_ACCOUNT_INFO` 的第三方调用方：

```java
if ("get_account_oneplus_token".equals(command)) {
    if (OPVersionUtil.isVersionInTheInterval(getContext(), callingPackage)) {
        AccountLogUtil.log_info("OPAccountProvider", "get_account_oneplus_token isVersionIn ");
        bundle2.putString("token", a(callingPackage));
    } else {
        bundle2.putString("token", oldSecondaryToken);
    }
    return bundle2;
}
```

* **安全修复机制**：将自定义权限 `com.oneplus.account.READ_ACCOUNT_INFO` 的保护级别严格收紧为 `android:protectionLevel="signature"`（并配合调用方签名白名单校验），确保仅同签名的官方系统/OEM 应用可访问 `OPAccountProvider`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Doyensec (2026-11-30) — Preinstalled but Not Safe: OnePlus OEM App Session Takeover Vulnerability](https://blog.doyensec.com/2026/11/30/oneplus-session-takeover.html)

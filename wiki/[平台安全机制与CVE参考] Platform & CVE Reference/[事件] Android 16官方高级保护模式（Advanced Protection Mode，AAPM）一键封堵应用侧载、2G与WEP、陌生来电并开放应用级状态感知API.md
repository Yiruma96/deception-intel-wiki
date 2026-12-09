# [事件] Android 16官方高级保护模式（Advanced Protection Mode，AAPM）一键封堵应用侧载、2G与WEP、陌生来电并开放应用级状态感知API

* **攻击类型**：平台反诱骗硬隔离与高危入口对抗（Android 16 面向高风险用户推出单开关系统级安全锁死模式 AAPM，集中封堵非商店 APK 侧载、不安全无线连接、陌生来电及信息钓鱼链接，并开放系统服务供高敏应用实时感知与加严鉴权）
* **活跃时间与地区**：Android 16 起推出（官方文档页面记录截至 2026-07） · 全球 · 面向记者、社会活动人士（journalists and activists）等高风险受众及普通安全敏感用户
* **涉事软件与样本**：涉及系统机制与官方接口包括 Android 16 `Android Advanced Protection Mode`（AAPM）、`android.permission.QUERY_ADVANCED_PROTECTION_MODE`、`android.security.advancedprotection.AdvancedProtectionManager`、`isAdvancedProtectionEnabled`、`AdvancedProtectionManager.Callback`、`registerAdvancedProtectionCallback(mainExecutor, aapmCallback)`；无单一归属恶意样本哈希与本地样本归档

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：高风险用户开启单键式高级保护模式（AAPM）收拢全端攻击面

* **行为序列与强迫交互**：
  1. 针对记者、社会活动人士等易遭定向钓鱼、恶意侧载与基站/网络降级攻击的高风险人群，Android 16 引入全新的 **Android Advanced Protection Mode（AAPM，高级保护模式）**。
  2. 用户只需在系统中启用这单一设置开关，系统便自动执行一组预设的强加固配置（以优先保障安全为原则，允许牺牲部分易用性与非必要功能以最小化攻击面）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：系统底层同步实施五大硬阻断策略封死传统诱骗入口

* **行为序列与强迫交互**：
  1. **彻底阻断应用侧载（Blocked app sideloading）**：开启 AAPM 后，系统在安装链路直接封锁通过浏览器、IM 软件或文件管理器发起的非官方渠道 APK 侧载安装，使传统借短信链接或客服引导侧载恶意 APK 的诱骗链在安装入口即被切断。
  2. **禁用不安全网络协议（Disabled 2G and WEP network connections）**：强制禁用易遭伪基站劫持或破解的 2G 蜂窝网络与 WEP Wi-Fi 加密连接。
  3. **拦截未知号码来电（Blocked calls from unknown numbers）**：直接拦截来自陌生号码的语音来电，压缩“假冒公检法/假冒客服”通过带外语音通话实施远程心理操控的接触渠道。
  4. **启用信息应用链接垃圾/反诈保护（Enabled spam protection mechanisms for links in messaging apps）**：在短信/信息应用中强制开启针对可疑链接的垃圾信息与反欺诈防护机制。
  5. **激活取证日志（Active forensic logging）**：开启端侧高强度安全取证日志记录，保留异常行为与攻击溯源证据。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：第三方金融与高敏应用通过 API 感知 AAPM 状态联动收紧鉴权

* **行为序列与强迫交互**：
  1. 面向注重安全的用户群体的应用（如银行、支付、加密通信及政务服务类应用）可在其 `AndroidManifest.xml` 中声明 `android.permission.QUERY_ADVANCED_PROTECTION_MODE` 权限。
  2. 应用在初始化阶段及运行期通过 `getSystemService(AdvancedProtectionManager::class.java)` 主动查询 `aapmManager?.isAdvancedProtectionEnabled` 状态，确认当前设备是否处于高级保护模式。
  3. 当检测到用户已开启 AAPM 时，应用应主动激活额外的自定义防护措施（如禁用高风险快捷功能、强制施行更严格的强身份认证策略）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：运行时实时监听 AAPM 开关变更防范中途降级拆盾

* **行为序列与强迫交互**：
  1. 由于用户可在应用运行期间随时打开或关闭 AAPM 总开关，应用应在初始化阶段（如 `onStart`）注册 `AdvancedProtectionManager.Callback`（通过 `registerAdvancedProtectionCallback(mainExecutor, aapmCallback)`），实时接收 `isEnabled` 状态变化事件，并配合启动时按需查询确保状态同步（注：应用进程终止后已注册回调会被系统清除，故须在初始化阶段重新注册并查询）。
  2. 当回调返回 `isEnabled == true` 时立即锁定高风险操作；当回调返回 `isEnabled == false` 时（意味着用户或潜在受诱导人员在系统设置中关闭了 AAPM 防护），应用可据此感知风险环境变化并及时调整安全策略或限制敏感业务放行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **AndroidManifest 权限声明**：
  ```xml
  <uses-permission
      android:name="android.permission.QUERY_ADVANCED_PROTECTION_MODE" />
  ```
* **按需查询与运行时状态监听核心 Kotlin 代码（官方 SDK 规范）**：
  ```kotlin
  import android.security.advancedprotection.AdvancedProtectionManager
  import java.util.concurrent.Executor

  // 1. 获取系统服务并即时查询 AAPM 状态
  val aapmManager = getSystemService(AdvancedProtectionManager::class.java)

  if (aapmManager?.isAdvancedProtectionEnabled == true) {
      // 用户处于高级保护模式：禁用高风险功能，强制更严格身份认证
  }

  // 2. 定义并注册运行时开关变更回调（如在 onStart 中注册）
  val aapmCallback = AdvancedProtectionManager.Callback { isEnabled ->
      if (isEnabled) {
          // 用户开启了高级保护模式：立即收紧安全策略
      } else {
          // 用户关闭了高级保护模式：可按策略调整限制或触发降级风控审计
      }
  }

  aapmManager?.registerAdvancedProtectionCallback(
      mainExecutor,
      aapmCallback
  )
  ```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Advanced Protection Mode (AAPM) | Security - Android Developers](https://developer.android.com/privacy-and-security/advanced-protection-mode)

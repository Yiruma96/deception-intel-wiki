# [事件] Black Hat Asia 17剖析Android插件化与多开容器（VirtualApp与DroidPlugin）静默继承宿主未声明高危权限机制

* **攻击类型**：Android 应用层虚拟化与插件化滥用 · 宿主容器预先声明海量高危权限令未安装恶意 APK 免弹窗静默继承权限、动态加载模块化木马（PluginPhathom）及无重打包双开凭据钓鱼（Dual Instance / DualTwitter）
* **活跃时间与地区**：2017 年 3 月（Black Hat Asia 2017 披露；研究统计样本覆盖 2015 年 7 月至 2017 年 2 月，其中 `Trojan.Ihide` 最早发现于 2016 年 7 月，Avast 披露 `Dual Instance` 于 2016 年 10 月，Palo Alto Networks 披露 `PluginPhathom` 于 2016 年 11 月） · 全球 Android 设备（Palo Alto Networks WildFire 数据库共捕获 **119,898** 个含 DroidPlugin 及其定制变种的样本，其中 **114,630** 个为恶意或灰产样本、**5,268** 个为良性应用；2016 年 Q1 与 Q2 出现大幅攀升，2016 年末每月新增约 1,000–2,000 个；合法代表应用 Parallel Space 在 Google Play 安装量达 **5,000 万次**）
* **涉事软件与样本**：
  * **恶意家族与样本**：`PluginPhathom`（由 `Trojan.Ihide` 演进重构而来，内含 9 个独立恶意插件 APK）、`Dual Instance` / `DualTwitter`（针对官方 Twitter 应用及同类针对官方 Instagram 应用的双开钓鱼木马）
  * **滥用框架与测试环境**：DroidPlugin（奇虎 360 开源插件化框架，测试中宿主预声明 125 项 Android 权限及每类 10 个桩组件）、VirtualApp / VirtualCore、DynamicAPK、Parallel Space（LBE Tech）、Go-Multiple（GO Dev Team X）、Parallel Accounts（ImaTech Innovations）、Parallel Box（ParallelBoxTeam）、Multiple Accounts、Multi Accounts、Gemini
  * **披露示例包名与路径**：`com.panw.lab.blackhatdemo`、`com.droidplugin.demo`、`com.droidplugin.demo:PluginP02`、`com.morgoo.droidplugin.stub.ServiceStub$StubP08$P00`、`/data/data/com.droidplugin.demo/Plugin/com.panw.lab.blackhatdemo/data/com.panw.lab.blackhatdemo`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：以多开或常规宿主形态诱导安装并预占全量权限

* **行为序列与强迫交互**：
  1. 在免 Root 设备上，攻击者利用用户同时登录多个社交账号（如个人与工作 Twitter 账号）的需求，或以普通宿主应用形态，诱导受害者安装内嵌 DroidPlugin、VirtualApp（VirtualCore）等插件化 SDK 的宿主 App（Host App）。
  2. 由于插件运行期间无法向系统动态申请自身未声明的权限，宿主 App 必须在 `AndroidManifest.xml` 中预先声明几乎全部常用 Android 权限（例如 DroidPlugin 宿主声明了 **125 项权限**）以及每类组件各 10 个预定义桩组件（如 `stubActivity01`、Stub Service、Receiver 与 Content Provider），从而在安装阶段一次性获取系统级信任基座。
  3. 宿主 App 本身静态代码中不包含任何可疑 API 调用或恶意逻辑，借此规避应用市场与传统静态杀毒引擎的审核。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：后台热拉取插件并挂钩 ClassLoader 免安装加载

* **行为序列与强迫交互**：
  1. 宿主 App 启动后，从远程服务器动态拉取独立的恶意插件 APK（如 `PluginPhathom` 的模块包），或拉取未篡改的官方正版 APK（如 `DualTwitter` 加载正版 Twitter APK）。
  2. 插件化框架通过 Java 反射与动态代理拦截 Android 系统 `BaseDexClassLoader` 及其内部的 `DexPathList`（`DexElement` 数组），调用 `loadDex` 将位于宿主私有路径（而非 `/data/app/`）的插件 APK 直接插入 `DexElement` 列表。
  3. 整个加载过程无需调用系统安装器（PackageInstaller），不弹出任何系统安装确认界面或权限变更提示，用户对此完全无感；更新恶意模块时亦仅需从远端下载新 APK 替换旧插件即可，全程免 Root、零交互。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：共享 UID 静默继承宿主未声明高危权限与组件劫持

* **行为序列与强迫交互**：
  1. 在 Android 系统中，只有经安装器安装的应用才会获得唯一 UID；被动态加载的插件 APK 从系统视角并非独立应用，因此所有插件均**与宿主 App 共享同一个 UID**（尽管可在不同 PID 进程如 `{host_pkg}:PluginP02` 中运行）。
  2. 由于绝大多数插件容器并未剥离宿主已持有的权限，插件运行后自动、免弹窗继承宿主预声明的全部高危权限（Undeclared But Granted Permissions），Android 原生权限隔离与数据隔离模型完全失效。
  3. 当插件调用 `startActivity`、`startService` 等组件生命周期 API 时，容器的 Proxy Hook 拦截已缓存的 AMS Binder 对象（`ActivityManagerNative.gDefault`），将原本未在宿主清单注册的插件组件名偷梁换柱为预定义的桩组件（如 `$$StubActivity01` 或 `stub.ServiceStub$StubP08$P00`），待 AMS 调度回 `ActivityThread.mH.mCallback`（`handleLaunchActivity`）后再解包还原为真实插件组件执行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：模块化木马窃密与无重打包双开界面钓鱼收割

* **行为序列与强迫交互**：
  1. **模块化远控收割（案例：`PluginPhathom`）**：由 `Trojan.Ihide` 重构而来的 `PluginPhathom` 将恶意功能拆分为 **9 个独立插件 APK** 按需动态下发，包括专门窃取通讯录的 `contact` 插件、窃取本地文件的 `file` 插件以及负责静默替换升级各模块的 `update` 插件，协同执行拍照、截屏、录音、拦截与发送短信等行为。
  2. **无重打包双开凭据钓鱼（案例：`Dual Instance` / `DualTwitter`）**：针对已加强反重打包校验的社交应用，恶意宿主无需反编译或篡改官方 APK，直接借 VirtualApp 在自身容器内原封不动运行正版 Twitter（或 Instagram）APK；用户在“正版界面”输入账号密码时，完全控制的宿主进程直接 Hook 登录窗口 `EditText` 的相关输入函数实施键盘记录与凭据窃取，同时还可跨插件读取同 UID 下容器本地文件系统存储的数据及原生 C++ WebView 共享的 Cookie 与表单状态。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **ClassLoader 与 AMS 代理挂钩核心流程（DroidPlugin）**：
  * 系统 `ActivityThread` 启动 Activity 时依赖 `r.packageInfo.getClassLoader()` 与 `mInstrumentation.newActivity(cl, component.getClassName(), r.intent)`；宿主挂钩 `BaseDexClassLoader` 的 `DexElement` 并注入插件 `loadDex` 路径。
  * 宿主通过替换 `ActivityManagerNative.getDefault()` 返回的 `Singleton<IActivityManager> gDefault` 代理对象拦截 `startActivity` / `startService`，并使用 `ActivityThread.mH.mCallback` 挂钩 `handleLaunchActivity` 实现桩组件替换与还原：
  ```xml
  <!-- 宿主 AndroidManifest.xml 预定义桩组件 -->
  <activity android:name="$$StubActivity01" />
  ```
  ```java
  ActivityManagerNative.getDefault() {
      gDefault.get();
  }
  Singleton<IActivityManager> gDefault;
  // ServiceManager.getService("activity");
  // IActivityManager am = asInterface();
  ```

* **容器寄生状态逆向校验与对抗（PluginKiller 原理）**：
  * **清单与运行时错位特征**：插件原始清单声明 `<service android:name="com.panw.lab.BlackHatDemo" />` 且未声明高危权限，但运行期 `ActivityManager.getRunningServices` 返回桩名 `com.morgoo.droidplugin.stub.ServiceStub$StubP08$P00`；插件获授宿主预声明的 **125 项**未声明权限；共享 UID 进程呈现 `{host_pkg}:PluginP02`（如 `com.droidplugin.demo:PluginP02`）；`dataDir` 路径暴露宿主容器前缀 `/data/data/com.droidplugin.demo/Plugin/com.panw.lab.blackhatdemo/data/com.panw.lab.blackhatdemo`（正常应为 `/data/data/com.panw.lab.blackhatdemo`）。
  * **组件行为与静态广播特征**：DroidPlugin 仅预定义 10 个桩 Activity 与 10 个桩 Service，且将插件清单中的静态 BroadcastReceiver 解析后转为运行时动态注册。若预先在清单定义默认禁用的静态接收器并在运行期启用，在真实系统中可正常生效，而在虚拟容器内会实例化失败：
  ```xml
  <receiver android:name=".AntiReceiver"
            android:enabled="false">
      <intent-filter>
          <action android:name="ANTI_STATIC" />
      </intent-filter>
  </receiver>
  ```
  ```java
  // 运行期尝试启用静态声明的禁用广播接收器，在 DroidPlugin 虚拟环境中无法生效
  ctx.getPackageManager().setComponentEnabledSetting(
      ComponentName, COMPONENT_ENABLED_STATE_ENABLED, ...
  );

  // 应用自毁入口示例（MainActivity.onCreate）
  public class MainActivity extends Activity {
      @Override
      protected void onCreate(Bundle savedInstanceState) {
          if (isLoadedAsPlugin()) {
              TerminatesApp();
          }
          ...
      }
  }
  ```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Don't Let Your App Play As An Android Plugin - Black Hat Asia 17](https://blackhat.com/docs/asia-17/materials/asia-17-Luo-Anti-Plugin-Don't-Let-Your-App-Play-As-An-Android-Plugin.pdf)
  * [https://blackhat.com/docs/asia-17/materials/asia-17-Luo-Anti-Plugin-Don](https://blackhat.com/docs/asia-17/materials/asia-17-Luo-Anti-Plugin-Don)
  * [Anti-Plugin: Don't Let Your App Play As An Android Plugin Whitepaper - Black Hat Asia 17](https://www.blackhat.com/docs/asia-17/materials/asia-17-Luo-Anti-Plugin-Don't-Let-Your-App-Play-As-An-Android-Plugin-wp.pdf)

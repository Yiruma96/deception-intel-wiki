# [事件] Android 16官方行为变更规范引入本地网络访问保护（Local Network Protection）纳入附近设备权限组封堵免授权局域网探测

* **攻击类型**：高危权限滥用与平台隐私保护对抗（仅凭普通 `INTERNET` 权限静默扫描局域网设备/本地端口、跨应用设备指纹追踪及粗放传感器权限滥用，与 Android 16 本地网络保护及细粒度权限管控对抗）
* **活跃时间与地区**：2025 年 Q2（25Q2 Beta 3 起开放选择启用测试）至 2026 年 Q2（26Q2 推进强制实施） · 全球 · 影响所有以 Android 16（API 级别 36）或更高版本为目标平台的应用（其中 GPU 系统调用过滤率先在搭载 Mali GPU 的 Pixel 6–9 系列生产构建上默认生效）
* **涉事软件与样本**：涉及平台规范与权限/属性机制包括 Android 16（API level 36）、`INTERNET` 权限、`NEARBY_WIFI_DEVICES` 权限（`Nearby devices` / 附近设备权限组）、`RESTRICT_LOCAL_NETWORK` Appcompat 兼容标志、`NsdManager`、`Cronet` / `OkHttp` / Android WebView、`BODY_SENSORS` / `BODY_SENSORS_BACKGROUND` 迁移至 `android.permissions.health` 细粒度权限（`READ_HEART_RATE`、`READ_HEALTH_DATA_IN_BACKGROUND`、`FOREGROUND_SERVICE_TYPE_HEALTH`）、Safer Intents（`android:intentMatchingFlags`：`enforceIntentFilter` / `none` / `allowNullAction`）、`MediaStore#getVersion()` 版本隔离、Mali GPU IOCTL SELinux 过滤（`/dev/mali0`）；无单一归属恶意样本哈希与本地样本归档

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：普通联网权限掩护下的静默局域网扫描与指纹追踪面暴露

* **行为序列与强迫交互**：
  1. 在 Android 16 引入保护机制之前，任何仅申请常规 `INTERNET` 安装时权限的 Android 应用（含恶意软件与违规采集类 SDK），均可无感知地向用户所处 Wi-Fi 或以太网局域网（LAN）发起出站/入站连接与服务发现请求。
  2. 攻击者或灰产追踪 SDK 利用原生套接字、托管代码套接字、`Cronet` / `OkHttp` 等网络库以及应用内嵌 `Android WebView`，对局域网内网段（包括 `192.168.0.0/16`、`172.16.0.0/12`、`10.0.0.0/8`、`100.64.0.0/10` CGNAT、`169.254.0.0/16` 链路本地地址及 IPv6 链路本地/直连路由/Thread 桩网络）执行 TCP/UDP 单播、多播（`224.0.0.0/4`、`ff00::/8`）及广播（`255.255.255.255`）探测，或通过 mDNS / SSDP 解析 `.local` 局域网服务，进而生成用户设备数字指纹并推断物理位置。
  3. 同时，在旧版本目标应用中，恶意或越权应用常借单一宽泛的 `BODY_SENSORS` / `BODY_SENSORS_BACKGROUND` 权限静默采集后台健康传感器数据，并利用未受限的 `MediaStore#getVersion()` 全局一致性返回值进行跨应用指纹识别，以及通过构造畸形隐式/显式 Intent 绕过组件过滤器。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：Android 16 本地网络保护（LNP）在网络栈底层拦截未授权 LAN 流量

* **行为序列与强迫交互**：
  1. Android 16 推出 **Local Network Protection（本地网络保护，LNP）** 项目，并规划在 **25Q2 至 26Q2** 两代版本间完成从开发者选择性测试（Opt-in）向后续版本强制执行的过渡。
  2. 限制直接在 Android 网络协议栈底层实现，统一覆盖原生/托管代码套接字、`Cronet`、`OkHttp` 及基于其上的所有网络 API（`WebView` 发起的局域网流量亦继承宿主应用权限状态；仅局域网 DNS 服务器 53 端口通信及使用 Output Switcher 应用内选择器的场景豁免）。
  3. 当未获授权的应用尝试向本地网络地址建立出站 TCP 连接、接受入站 TCP 连接、收发 UDP 单播/多播/广播或解析 `.local` 服务时，出站与入站 LAN 请求均被底层直接阻断，调用 `send` 或其变体函数的套接字立即收到 `EPERM` 或 `ECONNABORTED` 错误（而互联网出站/入站流量不受影响）。
  4. 在 25Q2 测试阶段，`NsdManager` 等在应用进程外执行本地网络操作的框架 API 暂不受兼容标志影响，但未来 Android 版本将把全部本地网络访问统一收口至“附近设备（Nearby devices）”权限组下的**全新运行时权限**进行强制约束。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：高敏权限迁移与诱导用户前往系统设置手动放行的潜在对抗转移

* **行为序列与强迫交互**：
  1. 在本地网络访问被纳入运行时权限管控后，未声明及未获批 `NEARBY_WIFI_DEVICES`（及后续版本中的专有本地网络权限）的应用将无法执行局域网探测，迫使需要继续访问局域网的应用在清单中显式声明权限，并引导用户在系统路径 **`设置 > 应用 > [应用名称] > 权限 > 附近的设备 > 允许`**（原文韩文路径：`설정 > 앱 > [애플리케이션 이름] > 권한 > 근처 기기 > 허용`）中手动授予许可，一旦用户拒绝或撤回权限，局域网访问即刻中断。
  2. 在健康与健身传感器权限方面，面向 Android 16（API 36）及以上版本的应用不再使用宽泛的 `BODY_SENSORS` 与 `BODY_SENSORS_BACKGROUND`，而必须迁移至 `android.permissions.health` 下的细粒度权限（如 `READ_HEART_RATE` 与后台权限 `READ_HEALTH_DATA_IN_BACKGROUND`，同时影响 `Wear OS` `HEART_RATE_BPM`、`Sensor.TYPE_HEART_RATE`、`ProtoLayout` 及 `FOREGROUND_SERVICE_TYPE_HEALTH`）。
  3. 迁移至细粒度健康权限的移动应用**必须显式声明一个用于展示应用隐私权政策的 Activity**（与 Health Connect 要求一致）；若未能提供合理使用说明或隐私声明入口，系统将直接**撤销其相关权限**，压低伪装工具静默采数与糊弄授权的空间。
  4. 针对媒体权限弹窗，面向 SDK 36+ 的应用在申请照片和视频访问权限且用户选择“限制对所选媒体的访问”时，照片选择器会预先勾选该应用自身拥有的照片；若用户取消勾选其中任意预选项，系统将立即撤销该应用对该照片和视频的访问权限。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（原研判记录提示，未来恶意或灰产应用在 LNP 强制生效后，可能借设备互联、投屏或局域网辅助类借口诱导用户前往系统设置放行“附近的设备”权限）。

#### 阶段 4：Safer Intents、MediaStore 隔离与 Mali GPU IOCTL 封堵深层攻击面

* **行为序列与强迫交互**：
  1. **Safer Intents（接收端严格 Intent 匹配）**：继 Android 15 约束发送端后，Android 16 将控制权延伸至接收端应用，允许开发者通过清单属性 `android:intentMatchingFlags` 启用严格校验（`enforceIntentFilter`），强制跨应用的显式 Intent 必须匹配目标组件的 `<intent-filter>`，且无 Action 的 Intent 不得解析到任何 `<intent-filter>`（未来版本规划设为全局默认强制行为），拦截恶意应用利用宽泛 Intent 解析劫持组件或投递伪造请求。
  2. **MediaStore 版本锁定防指纹化**：面向 Android 16+ 的应用调用 `MediaStore#getVersion()` 时，返回的版本字符串改为**每个应用唯一**，移除可被恶意 SDK 用于跨应用设备指纹追踪的全局识别属性。
  3. **Mali GPU 系统调用过滤**：在搭载 ARM Mali GPU 的 Pixel 6–9 生产版本中，正式阻塞已弃用或仅限 GPU 开发调试的 Mali GPU IOCTL，并将性能分析类 IOCTL 严格限制于 Shell 进程或可调试应用，非授权应用调用 `/dev/mali0` 敏感 `ioctlcmd` 将直接触发 SELinux `avc: denied { ioctl }` 拒绝拦截（经 GFXBench 验证无损图形性能与正常 Vulkan/OpenGL 接口）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **本地网络保护（LNP）测试开关、授权判定与底层报错特征**：
  * 开发者/安全测试人员在搭载 25Q2 Beta 3+ 的设备上通过 ADB 切换兼容标志启用或关闭 LNP 强制拦截：
  ```bash
  adb shell am compat enable RESTRICT_LOCAL_NETWORK <package_name>
  adb shell am compat disable RESTRICT_LOCAL_NETWORK <package_name>
  ```
  * 未授予 `NEARBY_WIFI_DEVICES`（未来将替换为附近设备权限组新权限）时，调用套接字向本地网络发送数据将收到如下系统级拒绝错误：
  ```text
  sendto failed: EPERM (Operation not permitted)
  sendto failed: ECONNABORTED (Operation not permitted)
  ```
  * **受控本地网络地址定义清单**：
    * IPv4：`169.254.0.0/16`（链路本地）、`100.64.0.0/10`（CGNAT）、`10.0.0.0/8`、`172.16.0.0/12`、`192.168.0.0/16`（RFC1918）、广播地址 `255.255.255.255`、多播地址 `224.0.0.0/4`。
    * IPv6：链路本地（Link-local）、直连路由（Directly connected routes）、Thread 等桩网络（Stub networks）、多播地址 `ff00::/8`（排除蜂窝 WWAN 与 VPN 隧道，豁免本地 DNS 53 端口及 Output Switcher）。
* **Safer Intents 清单加固与 PackageManager 拦截日志特征**：
  ```xml
  <application
      android:intentMatchingFlags="enforceIntentFilter">
      <receiver
          android:name=".MyBroadcastReceiver"
          android:exported="true"
          android:intentMatchingFlags="none">
          <intent-filter>
              <action android:name="com.example.MY_CUSTOM_ACTION" />
          </intent-filter>
          <intent-filter>
              <action android:name="com.example.MY_ANOTHER_CUSTOM_ACTION" />
          </intent-filter>
      </receiver>
  </application>
  ```
  * 被阻断的跨应用非法 Intent 会在 Logcat 中触发如下告警（过滤语法）：
  ```text
  tag=:PackageManager & (message:"Intent does not match component's intent filter:" | message: "Access blocked:")
  ```
* **Mali GPU IOCTL SELinux 拦截审计日志特征**：
  ```text
  06-30 10:47:18.617 20360 20360 W roidJUnitRunner: type=1400 audit(0.0:85): avc: denied { ioctl } for path="/dev/mali0" dev="tmpfs" ino=1188 ioctlcmd=0x8023 scontext=u:r:untrusted_app_25:s0:c512,c768 tcontext=u:object_r:gpu_device:s0 tclass=chr_file permissive=0 app=com.google.android.selinux.pts
  ```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Behavior changes: Apps targeting Android 16 or higher - Android Developers](https://developer.android.com/about/versions/16/behavior-changes-16?hl=ko&_gl=1*6f1i4n*_up*MQ..*_ga*MTMzNzI2ODgwMC4xNzY0MjA1NTg5*_ga_6HH9YJMN9M*czE3NjQyMDU1ODgkbzEkZzAkdDE3NjQyMDU1ODgkajYwJGwwJGg5Mzk2NzI2MA)

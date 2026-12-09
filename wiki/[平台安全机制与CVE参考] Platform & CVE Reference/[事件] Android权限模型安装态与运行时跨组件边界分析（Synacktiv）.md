# [事件] Android权限模型安装态与运行时跨组件边界分析（Synacktiv）

* **攻击类型**：高危权限诱导与跨组件边界越权 · Android 权限模型（安装态 Unix GID 映射 / 运行时权限）与跨组件访问控制（ACL）边界失效分析
* **活跃时间与地区**：2023-04-21（THCon 2023 公开议题，基于 Android 13 安全架构） · 全球（约 70% 全球移动设备运行 Android 操作系统）
* **涉事软件与样本**：公开安全研究技术报告（Synacktiv / Jean-Baptiste Cayrou），未关联特定单一恶意家族或实样哈希；涉及 Android 系统核心组件与权限体系：`binder` 内核驱动、`SELinux`（Android 4.4 起强制开启）、`SECCOMP`（Android 8.0 起系统级强制开启）、`Bionic` 过滤配置、`Media Extractor`（原 `mediaserver`）、`Chrome` / `WebView` 沙盒、`Rust` 内存安全组件（蓝牙栈、`Keystore2`、超宽带栈、`DNS-over-HTTP/3`）、`Scudo` 堆分配器（Android 11 起）、`CFI` 控制流完整性（媒体解析器 Android 8.1 起、内核 Android 9 起），以及 `AndroidManifest.xml` 示例权限（`ACCESS_FINE_LOCATION`、`ACCESS_COARSE_LOCATION`、`READ_CONTACTS`、`WRITE_CONTACTS`、`CAMERA`、`READ_EXTERNAL_STORAGE`、`WRITE_EXTERNAL_STORAGE`、`INTERNET`、`ACCESS_NETWORK_STATE`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：底层沙盒隔离成型与高敏能力访问前提

* **行为序列与强迫交互**：
  1. Android 将所有应用程序视为不可信实体，基于最小权限原则通过 Linux 机制实施进程与数据隔离：包括离散访问控制（Linux UID/GID）、强制访问控制（SELinux MAC）以及系统调用过滤（SECCOMP）。
  2. 在安装阶段，系统为第三方应用分配 `10000 → 19999` 区间内的独立 UID（`u0_a<uid>`）及专属数据目录 `/data/data/<PKG_NAME>/`，并通过 `untrusted_app` SELinux 上下文限制其仅能读写自身沙盒文件，无法直接读取其他应用目录或 `system`（UID `1000`）、`shell`（UID `2000`）、`bluetooth`（UID `1002`）等系统保留账户资源。
  3. 随着 `ASLR`、`PIE`、`Scudo` 堆分配器、`CFI` 控制流完整性以及编译器检查（`UndefinedBehaviorSanitizer`、`BoundsSanitizer`、`ShadowCallStack`）与 Rust 重写（蓝牙栈、`Keystore2` 等）持续抬高远程漏洞利用与本地提权（LPE）门槛，恶意或被攻陷的应用（如经由浏览器漏洞被控）若想窃取设备中的邮件、会话、照片、视频或访问摄像头、麦克风、GPS 等传感器，需借助应用声明的权限及系统/应用间组件交互边界。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：安装态隐性授权与常规能力驻留

* **行为序列与强迫交互**：
  1. 应用程序以 APK 归档形式分发，并在 `AndroidManifest.xml` 中声明对外暴露的组件及所需的系统权限（`<uses-permission>`）。
  2. Android 将权限划分为安装态权限（Install-time permissions）与运行时权限（Runtime permissions）；其中部分权限直接映射到 Linux 底层的 Unix 用户组（Unix Groups），在安装时即随 UID/GID 生效，无需在运行期向用户弹出交互式授权确认框。
  3. 仅申请常规安装态权限或低敏感度权限的应用在安装及驻留终端阶段不易引起用户警觉，从而得以在目标设备上长期维持执行上下文。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：跨组件交互探测与访问控制边界跨越

* **行为序列与强迫交互**：
  1. 尽管进程之间默认隔离，但 Android 系统与各类应用必须通过 `binder` 内核驱动开展跨进程、跨组件交互（“Android isolates processes ... But the system needs to do things… It needs interactions !”）。
  2. 除直接映射到 Unix Groups 的权限外，另一类权限在组件与其他系统服务或应用组件交互时通过访问控制列表（ACL）在运行时检查（“Others are checked at runtime during interactions with other components”）。
  3. 在多上下文共存架构中，厂商签名或内置于固件中的特权应用（`priv_app` / `platform_app`，`uid=u0_a<uid>`）可绕过大多数 Android 服务的权限检查，系统应用（`system_app`，`uid=system (1000)`）拥有最高系统权限；当高权限导出组件在交互边界上的权限校验配置缺失或校验层级错配时，低权限的 `untrusted_app` 即可借跨组件调用路径跨过沙盒隔离与运行时授权弹窗限制。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：特权能力代理触达与敏感数据/传感器访问

* **行为序列与强迫交互**：
  1. 攻击者或恶意应用无需在自身界面弹出敏感权限确认框，即可通过受保护边界失守的导出组件，间接触发高权限上下文完成受限操作。
  2. 由此实现对受权限保护的设备敏感数据（邮件、聊天记录、相册与视频文件）以及硬件传感器（相机、麦克风、GPS 定位）的未授权访问，或进一步利用暴露组件中的攻击面推进本地提权（LPE）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **1. `AndroidManifest.xml` 权限声明与组件暴露示例（报告第 22 页）**：
```xml
<manifest xmlns:android="http://schemas.android.com/apk/res/android"
    package="com.example.myapplication">
    <uses-permission android:name="android.permission.ACCESS_FINE_LOCATION" />
    <uses-permission android:name="android.permission.ACCESS_COARSE_LOCATION" />
    <uses-permission android:name="android.permission.READ_CONTACTS" />
    <uses-permission android:name="android.permission.WRITE_CONTACTS" />
    <uses-permission android:name="android.permission.CAMERA" />
    <uses-permission android:name="android.permission.READ_EXTERNAL_STORAGE" />
    <uses-permission android:name="android.permission.WRITE_EXTERNAL_STORAGE" />
    <uses-permission android:name="android.permission.INTERNET" />
    <uses-permission android:name="android.permission.ACCESS_NETWORK_STATE" />
    <application
        ...
    </application>
</manifest>
```

* **2. 内核态 SELinux Hook 与策略规则结构（报告第 12–13 页）**：
```c
// Extract of fs/ioctl.c
SYSCALL_DEFINE3(ioctl, unsigned int, fd, unsigned int, cmd, unsigned long, arg)
{
    struct fd f = fdget(fd);
    int error;
    if (!f.file)
        return -EBADF;
    error = security_file_ioctl(f.file, cmd, arg);
    if (error)
        goto out;
    error = do_vfs_ioctl(f.file, fd, cmd, arg);
    // [...]
```
```text
allow appdomain app_data_file:file rw_file_perms;
  subjects: appdomain
  objects:  app_data_file:file
  actions:  {getattr open read ioctl lock w_file_perms}
```

* **3. 四类应用上下文与底层沙盒限制参数（报告第 14–18、27 页）**：
  * **Isolated（`isolated_app`）**：主要用于 Chrome 渲染进程，UID 范围 `u0_i<uid>`（`90000 → 99999`），每个隔离进程分配独立 UID。
  * **Untrusted（`untrusted_app`）**：用户安装的所有第三方应用，UID 范围 `u0_a<uid>`（`10000 → 19999`）。
  * **Privileged（`priv_app` / `platform_app`）**：预置固件或厂商签名应用，`uid=u0_a<uid>`，可绕过大多数 Android 服务权限校验。
  * **System（`system_app`）**：厂商签名的最高权限应用，运行身份为 `uid=system (1000)`。
  * **SECCOMP 系统调用白名单收紧**：Bionic 内置 `System`、`Application`、`Application Zygote` 三类配置；基础系统配置屏蔽 ARM64 中 17/271 个及 ARM 中 70/368 个系统调用，而受强化的 `Media Extractor` 仅放行约 34/271（ARM64）与约 42/364（ARM）个系统调用，`Chrome/WebView` 沙盒仅可见极有限文件系统并仅允许访问 3 个系统服务。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Synacktiv (2023-04-21) — The Android Security Model (THCon 23)](https://www.synacktiv.com/sites/default/files/2023-04/thcon23_The_Android_Security_Model.pdf)

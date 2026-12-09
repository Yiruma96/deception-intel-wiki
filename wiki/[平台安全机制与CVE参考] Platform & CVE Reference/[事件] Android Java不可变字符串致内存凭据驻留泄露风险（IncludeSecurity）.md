# [事件] Android Java不可变字符串致内存凭据驻留泄露风险（IncludeSecurity）

* **攻击类型**：高危权限诱导与终端后渗透窃密 · Java/Kotlin 不可变 `String` 内存驻留与进程堆转储凭据提取
* **活跃时间与地区**：2023 年底至 2024 年初（作者在某头部财富五百强科技企业 Android VR 产品及某知名新闻机构生产级 Java 系统中实证发现）· 2025-11-11（Include Security 公开白皮书与实验基准数据）· 全球范围 · 实验测得解除强引用后敏感字符串仍可在内存中驻留 `12–358` 秒（约 6 分钟）
* **涉事软件与样本**：受影响技术栈为采用 `java.lang.String` 存储用户口令、加密密钥、OAuth 令牌、API 密钥与信用卡数据的 Android（Java/Kotlin）及 JVM 应用；实验测试程序为 `MultiStringLifespanTracker.java`（在 MacBook Pro M4 Max / 128 GB RAM 与 `temurin-24.jdk` 环境运行，生成堆转储 `MultiStringLifespanTracker_dump.hprof` 约 4,928,491 字节）；分析工具涉及 `adb`、JDWP、JDK `jcmd` 与 Eclipse Memory Analyzer Tool (MAT)；无单一恶意样本 SHA-256

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：应用使用不可变 `String` 实例化敏感凭据

* **行为序列与强迫交互**：
  1. 开发者在 Android 或 Java/Kotlin 应用中将用户明文密码、数据库口令、OAuth 令牌或加密密钥直接赋值给不可变对象 `java.lang.String`（部分字面量还会进入 JVM String Pool 常量池长期保留）。
  2. 因为 `String` 对象内部状态一经创建便不可更改，Java 与 Android 运行时未提供任何 API 供应用在业务完成后主动将其字节清零。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：跨进程副本扩散与垃圾回收（GC）延迟驻留

* **行为序列与强迫交互**：
  1. 在 Android 多进程或跨组件架构中，若敏感 `String` 通过 `Intent.putExtra()`、AIDL、Binder Parcel 或 `ContentProvider` 传递，运行时会将其序列化进匿名共享内存（`ashmem`）缓冲区并在接收方进程的 Dalvik/ART 堆中反序列化出新的不可变 `String` 副本，导致同一明文口令同时驻留在发起进程堆、`ashmem` 与接收进程堆中。
  2. 即使应用主动将强引用变量置为 `null`（甚至显式调用 `System.gc()` 建议回收），由于 JVM/ART GC 的非确定性调度及 Android 为保障 UI 流畅度与电池续航实施的 GC 节流，低内存压力下字符串回收可被延迟数分钟乃至更久。
  3. 作者在 `MultiStringLifespanTracker.java`（4 线程并发、每秒分配 62.5 KB 字节数组制造内存压力）实验中测得，解除强引用后 `SuperDuperSecret_1` 至 `SuperDuperSecret_4` 仍存活长达 `357.193–358.165` 秒（不同内存压力配置下整体区间为 `12–358` 秒）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：利用调试通道、提权能力或侧信道捕获运行态内存

* **行为序列与强迫交互**：
  1. **USB 调试 / Root 内存转储**：攻击者在获得设备 Root 权限或目标应用为可调试构建、亦或设备开启 USB 调试（ADB）时，可通过读取 `/proc/<pid>/mem` 映射区，或通过 Java 调试线协议（JDWP）附加调试器直接扫描堆内对象；在服务器或桌面端则可通过 JDK `jcmd <pid> GC.heap_dump`、Windows `OpenProcess(PROCESS_VM_READ)` 与 `ReadProcessMemory()` 或内核提权漏洞获取全量进程内存快照。
  2. **非主动转储与微架构侧信道**：异常抛出或应用崩溃生成的堆栈跟踪（Stack Trace）与 Crash Dump 可能附带未回收的运行时字符串；在共享硬件或 VR/移动端环境下，原生代码还可利用近 6 分钟的暴露窗口实施针对 `String.equals()` 的 `Flush+Reload` / `Prime+Probe` 缓存计时攻击、ARM 瞬态执行攻击（Spectre/Meltdown）或功耗/电磁旁路分析。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 3 实景（报告原图）：Eclipse Memory Analyzer 加载 MultiStringLifespanTracker_dump.hprof 堆转储文件（1.7 MB、40.5k 对象）并在底层 Inspector 中定位 java.lang.String 实例](../assets/report_screenshots/p1_perm/blog-includesecurity-com-c43155a18f_6a721958.png)

#### 阶段 4：堆检索还原明文凭据与持久化磁盘残留扩大暴露面

* **行为序列与强迫交互**：
  1. 攻击者将导出的 `.hprof` 堆转储加载至 Eclipse Memory Analyzer Tool (MAT)，通过对象查询语言（OQL）直接检索堆中尚未被 GC 清理的 `java.lang.String` 实例，或对原始内存镜像执行高熵字符串扫描，直接提取明文用户口令、API 密钥与会话令牌。
  2. 报告同时指出关联隐患：若应用还将此类敏感数据写入设备闪存（`SharedPreferences`、SQLite 或本地文件），闪存磨损均衡（Wear-leveling）会在擦除后保留旧物理块供取证提取，且未在 `AndroidManifest.xml` 中显式配置 `android:allowBackup="false"` 的应用还可能通过 Android 自动备份服务将数据同步至 Google Drive。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

1. **堆转储生成与 OQL 明文凭据检索指令**
   ```text
   jcmd -l
   jcmd 36436 GC.heap_dump ~/Desktop/MultiStringLifespanTracker_dump.hprof
   ```
   ```sql
   SELECT s, s.toString() FROM java.lang.String s WHERE (s.toString().indexOf("Super") >= 0)
   ```

2. **`MultiStringLifespanTracker.java` 内存驻留时长量化核心逻辑**
   ```java
   String secretStr = new String("SuperDuperSecret_" + stringId);
   ReferenceQueue<String> queue = new ReferenceQueue<>();
   WeakReference<String> weakRef = new WeakReference<>(secretStr, queue);
   long startTime = System.currentTimeMillis();
   // 清除强引用使其进入可回收状态
   secretStr = null;
   while (true) {
       if (queue.poll() != null) {
           long durationMs = System.currentTimeMillis() - startTime;
           // 实测日志输出在解除强引用后 357.193s ~ 358.165s 才触发 GC 回收
           break;
       }
       Thread.sleep(1000);
       // 循环分配 62,500 字节数组模拟应用内存压力
   }
   ```

3. **安全存储与即时覆写清零修复对照**
   ```java
   // 不安全：不可变 String 置 null 仅断开强引用，字节内容仍滞留堆内存直至不确定时刻的 GC
   String password = "secret";
   password = null;

   // 推荐做法：使用可变 char[]（且应直接从用户输入填充，避免从字面量转换）并在用完后立即显式清零
   char[] passwordChars = /* read directly from user input */;
   // 使用完毕后立即覆写擦除
   Arrays.fill(passwordChars, '\0');
   ```
   * 配套防御基线：长期凭据应托管于硬件隔离容器（Android Keystore TEE / StrongBox、iOS/macOS Keychain Secure Enclave、Windows DPAPI、Linux GNOME Keyring/KDE Wallet）；禁止在日志或异常栈中打印敏感数据；在 `AndroidManifest.xml` 设置 `android:allowBackup="false"`；在 CI/CD 中接入 Semgrep 等静态审计规则拦截敏感口令使用 `String` 的模式。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Include Security (2025-11-11) — Immutable Strings in Java: Are Your Secrets Still Safe?](https://blog.includesecurity.com/2025/11/immutable-strings-in-java-are-your-secrets-still-safe)
  * [OWASP MASTG — Testing Memory for Sensitive Data (MASTG-TEST-0011)](https://mas.owasp.org/MASTG/tests/android/MASVS-STORAGE/MASTG-TEST-0011/)

# [事件] Android银行应用加固RASP检测与执行脱节致深链越权转账（Ostorlab）

* **攻击类型**：高危权限诱导与端侧安全控制失效 · RASP 检测/执行脱节绕过及未鉴权 Browsable 深链越权创建交易
* **活跃时间与地区**：2026 年 8 月 12 日公开披露 · 全球 · Ostorlab 对 5 款生产环境移动银行应用（覆盖 Android 与 iOS，分别采用 4 种商业应用加固/RASP 产品）开展受控实测，在全部测试应用中均复现“检测有效但执行/授权层失效”缺陷
* **涉事软件与样本**：
  * **受测对象**：5 款生产环境 Android / iOS 银行应用（报告未公开具体银行名称，以模糊化/脱敏标识展示）；集成 4 种商业移动应用加固（Mobile App Shielding / RASP）产品，其中首款 Android 应用还叠加了开源 Root 检测库、Dart 编译期检测及第 4 方遥测共 4 套独立控制机制，并在 `AndroidManifest.xml` 中声明 `<queries>` 查询 `su`、Magisk 与 KingRoot 包名
  * **逆向暴露的典型文件与符号**：随机化加壳 SO 库 `libGHDSDFIUPOIFDLS8DSFN23LK.so`（导出符号 `_3Wbwdz5QepMbJNn8CiW3HwFivKZsZoNvu`）、动态注册原生层与单点 Java 门控类 `util/h/xz/co/rd.java`（方法 `rd.m13674` 运行时 Unicode 名 `ˎ`、`rd.m13676` 运行时 Unicode 名 `Ι`、`rd.m13677`）及其底层原生库 `libc31a.so` / `libb6a5.so`（`Java_util_h_xz_co_rd_a`）
  * **恶意深链载荷**：`<script>window.location.href = "app://quickpay?payee=BrowserAttacker&amount=200.00";</script>`（通过已导出且带 `BROWSABLE` 类别的交易 Activity 直接写入未授权转账记录）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：非 Root 洁净设备上的浏览器深链诱导与未鉴权入口暴露

* **行为序列与强迫交互**：
  1. 在一款接受实测的生产环境银行应用中，开发者为快捷支付页面配置了 Android `Activity` 组件，不仅将其标记为 `exported="true"`，还在 `<intent-filter>` 中加入了 `BROWSABLE` 类别与自定义 Scheme（`app://quickpay`），使其允许被手机浏览器直接拉起。
  2. 该导出的交易 Activity 在将请求写入交易仓库（transaction repository）前，未执行任何登录态校验、会话检查或调用方身份验证。
  3. 攻击者在恶意或被控网页中嵌入仅一行的 JavaScript 跳转代码：当受害者在**完全洁净、未 Root、未安装任何 Hook 框架**的正常手机浏览器中访问该页面或点击跳转链接时，浏览器自动触发自定义 Scheme 深链 `app://quickpay?payee=BrowserAttacker&amount=200.00`。
  4. 由于设备环境完全正常，商业 RASP/加固产品未检测到任何 Root、模拟器或调试特征而全程静默放行；银行应用被直接拉起并在清除所有本地数据、无人登录的状态下向交易列表写入第 6 条记录（基线为 5 条），将收款人 `BrowserAttacker` 与金额 `200.00` 直接落入交易记录。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：本地属性区域篡改与“无取证崩溃”外层 RASP 门控绕过

* **行为序列与强迫交互**：
  1. 在首款受测银行应用中，外层保护在启动约 5 秒后通过清零 ARM64 全部通用寄存器（`x6..x30 = 0, sp = 0, pc = 0`，仅保留标记 `x0=0xdef040f0`）并触发 `SIGSEGV`（`fault addr 0x0`）的方式自毁进程，仅留下 `#00 pc 0x0 <unknown>` 的单帧堆栈以掩盖检测位置。
  2. 攻击者/评估方采用无痕内核级 `kprobe` 系统调用追踪（不向目标进程注入任何代码）发现，该外层门控既未打开任何 `/dev/goldfish_pipe`、`/dev/qemu_pipe` 设备文件，也未扫描磁盘 `su` 路径，而是分 3 次读取 `/dev/__properties__/` 下的约 150 个系统属性文件（如 `qemu_hw_prop`、`vendor_qemu_prop`、`userdebug_or_eng_prop`、`build_prop`、`fingerprint_prop`）以及 `/proc/self/maps`（3 次）、`/proc/self/status`、`/proc/self/comm` 与 `/sys/fs/selinux/context`。
  3. 由于 `/dev/__properties__/` 基于 `tmpfs` 内存文件映射且应用未对属性值做任何完整性/真实性校验，具备特权的攻击者在应用启动前按 `prop_info` 记录结构原地将 `dev-keys`、`userdebug`、`qemu`、`goldfish`、`emulator`、`ranchu` 等敏感字符串批量改写（同时保持 465 条属性索引完整性并验证 `sdk: '31'` 正常解析），随后启动银行应用。
  4. 篡改完成后，不修改 APK、不加载任何 Hook，应用不再触发 `SIGSEGV` 崩溃，进程持续存活并成功渲染 UI（弹出系统通知授权提示 `"Allow ... to send you notifications?"`）且正常加载原生库。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 2 实景（报告原图）：Ostorlab 评估证据页展示属性篡改前 SIGSEGV 寄存器清零崩溃（x0=0xdef040f0, pc=0, sp=0）与篡改 /dev/__properties__/ 后进程保活及复现 PoC 脚本](../../assets/report_screenshots/p1_perm/blog-ostorlab-co-7ab27dd7fe_d946a97a.png)

#### 阶段 3：单点整数裁决汇聚与时序窗口挂起注入绕过

* **行为序列与强迫交互**：
  1. 针对第二款采用高强度混淆与原生加密的 Android 银行应用（包含 4,129 个启动解密的加密 Java 方法体、JIT `PROT_READ|PROT_WRITE|PROT_EXEC` 每 85ms 动态生成销毁检测代码、堆栈逐字符拼装字符串、Unicode 相似字符方法名及内联 `svc` 系统调用），测试发现：正常启动后约 1 秒窗口期内核检查一次 `/proc/self/status` 中的 `TracerPid` 与 `/proc/self/maps` 中的匿名可执行映射，若在启动后 1.0 秒附加 Frida 会立即返回 `{"c":7,"v":1,"p":{"id":107,"name":"Hooking Detected"}}` 并自杀，而 1.9 秒后附加调试器持续运行 120 秒却毫无告警。
  2. 攻击者采用**挂起启动（suspended launch）**方式在第一条指令执行前抢先占位，避开单次启动时间窗口。
  3. 逆向代码流后发现，原生层虽完成了复杂的环境检测，但全部裁决最终均通过 `util/h/xz/co/rd.java` 中的单一 Java 方法 `rd.m13674(Context, int)` 向上汇报——该方法接收随机整数 nonce，环境正常时原样返回该整数；全应用 8 处核心执行校验点（分布于 `j/ma.java`、`bk/a.java`、`ca/ma.java`、`ca/b.java`、`ca/a.java`、`y/b.java`）均仅比对 `rd.m13674(ctx, rnd) == rnd`。
  4. 攻击者跳过 Unicode 视觉混淆方法名，直接按类型签名解析并挂钩 3 个方法（`int(android.content.Context,int)`、`boolean(java.lang.Exception)`、`int(android.content.Context,int,int)`），令 `rd.m13674` 原样返回传入的随机整数参数，即可在单一动作内令全应用 8 处防护检查同时失效，进程持续存活超过 2 分钟无任何告警；对证书固定（Certificate Pinning）实施同等受控比对实验后，同一证书校验器在完全相同 Pin 列表下由拒绝抛出异常翻转为直接放行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 3 实景（报告原图）：Ostorlab 反编译源码技术详情页展示单个 Java 方法 rd.m13674(Context, int) 汇集反篡改裁决并在 8 处执行校验点被统一调用](../../assets/report_screenshots/p1_perm/blog-ostorlab-co-7ab27dd7fe_d71ba1ef.png)

#### 阶段 4：iOS 自校验缺失与极简指令修补（及“只检测不阻断”的空壳遥测）

* **行为序列与强迫交互**：
  1. 在受测 iOS 银行应用中，安装包内置 36.8 MB 主二进制、19.6 MB Flutter 框架、35.0 MB 保护框架、0.07 MB 越狱检测模块等 7 个二进制文件；但遍历全部符号与保护框架内 1,761 处直接内联系统调用后发现，没有任何一处调用 `SecStaticCodeCheckValidity`、`csops` 或校验 `__TEXT` 代码段哈希来验证自身代码签名完整性。
  2. 攻击者仅修补 3 处极简 ARM64 指令并重打包重签名：将越狱检测函数入口改为 `mov w0, #0; ret`（返回 Objective-C `NO`）；将 Flutter TLS 证书固定回调指令翻转为返回成功 `mov w0, #1` / `mov w8, #1`；将支付 SDK 证书校验 4 处拒绝分支的 `mov w1, #2`（取消连接）改为 `mov w1, #1`（回退系统默认校验），使重签名后的应用无任何告警正常运行。
  3. 另一款受测 Android 应用更极端：直接安装于普通未修改的 Root 手机上，未做任何补丁、Hook 或属性篡改，其加固层准确检测并上报了 Root 状态，但应用业务层对此完全忽略，径直进入并停留在登录页面，使加固沦为仅收集遥测而无阻断力的空壳。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

1. **导出且可浏览的未鉴权深链转账漏洞利用载荷**：
   ```html
   <script>
   window.location.href = "app://quickpay?payee=BrowserAttacker&amount=200.00";
   </script>
   ```
   * 对应 Activity 在清单中配置了 `exported="true"` 与 `BROWSABLE` 类别，且在写入交易仓库前缺乏登录态与调用方校验。
2. **原生层动态绑定与反分析对抗特征**：
   * 通过 `JNI_OnLoad @ 0x424264` 调用 `RegisterNatives` 动态隐藏导出符号，核心检测例程包括：`checkHooks @ 0x424e50`（扫描 `/proc/self/maps`）、`checkForFridaAgent @ 0x424c38`、`isSuExists @ 0x424940`、`isFoundMagisk @ 0x425a90`、`isFoundDangerousProps @ 0x424810`（读 `ro.build.tags`、`ro.debuggable`、`ro.secure`、`ro.hardware`、`ro.product.model`）、`isPermissiveSelinux @ 0x4248e8`、`getNativeSignature @ 0x42ca00`。
   * 另存在第二款应用通过检测 `/proc/self/status` 后刻意触发指令对齐错误 `SIGBUS {si_code=BUS_ADRALN, si_addr=0x8f19c0bf}` 强制进程中止；以及利用 Unicode 视觉同形字命名方法（反编译器显示 `m13674` 实为修饰字母 `ˎ` `U+02CE`；`m13676` 实为希腊大写字母 `Ι` `U+0399`），规避按方法名编写的传统 Frida 脚本。
3. **单点 Java 门控汇集 8 处安全决策（`util/h/xz/co/rd.java`）**：
   ```java
   j/ma.java:480      if (rd.m13674(ctx, nextInt) != nextInt)
   j/ma.java:551      if (rd.m13674(ctx, nextInt2) != nextInt2)
   bk/a.java:844      m9379 = rd.m13674(ctx, nextInt) == nextInt ? -91 : 808;
   bk/a.java:911      if (rd.m13674(ctx, nextInt2) == nextInt2)
   ca/ma.java:2298    if (rd.m13674(ctx, r0) == r0)
   ca/b.java:1331     if (rd.m13674(ctx, r0) == r0)
   ca/a.java:816      if (rd.m13674(ctx, r0) == r0)
   y/b.java:192,228   rd.m13674(ctx, SecureRandom.nextInt())
   ```
   * 其中 `m13676`（栈追踪反 Hook 自检）将 `StackTraceElement` 类名哈希与常量 `401672907667L` 比对；攻击者通过类型签名挂钩 `m13674`、`m13676`、`m13677` 三方法即可全盘接管裁决结果。
4. **iOS 无自校验下的 ARM64 极简指令篡改**：
   ```asm
   ; 越狱检测绕过：强制返回 NO (0)
   sub sp, sp, #0x40           ->  mov w0, #0; ret

   ; Flutter TLS Pinning 绕过
   ldrb w0, [sp, #8]           ->  mov w0, #1
   bic w8, w0, w0, asr #31     ->  mov w8, #1

   ; 支付 SDK 证书固定（4 处拒绝点由 cancel=2 改为系统回退=1）
   mov w1, #2                  ->  mov w1, #1
   ```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Ostorlab (2026-08-12) — Bypassing Mobile App Shielding: Where Detection Ends and Enforcement Fails](https://blog.ostorlab.co/mobile-shielding-rasp-detection-enforcement-gap.html)

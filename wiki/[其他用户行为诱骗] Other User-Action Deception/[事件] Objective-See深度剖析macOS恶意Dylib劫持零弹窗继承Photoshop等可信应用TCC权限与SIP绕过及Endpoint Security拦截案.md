# [事件] Objective-See深度剖析macOS恶意Dylib劫持零弹窗继承Photoshop等可信应用TCC权限与SIP绕过及Endpoint Security拦截案

* **攻击类型**：macOS 动态库（Dylib）滥用、路径劫持（`@rpath` Hijacking）、环境变量注入（`DYLD_INSERT_LIBRARIES` / `DEVELOPER_DIR`）与供应链木马化（以可信宿主进程上下文零弹窗继承 TCC 隐私访问权、突破应用防火墙及绕过 SIP）
* **活跃时间与地区**：2026-08-23（Objective-See 公开专题剖析，源自 DEF CON 34 演讲 `"Dylib Hijacking on macOS: Dead or Alive?"`，并回顾 Flashback、Equation Group、3CX 供应链攻击、CodeColorist SIP 绕过及 macOS 26 / Adobe Photoshop 2026 实战验证） · 全球 macOS 终端（涵盖 OS X 至 macOS 26 及 macOS 27 Endpoint Security 新特性） · 原文未统计单一全网感染总数（3CX 供应链木马化事件波及全球用户并一度通过 Apple 公证）
* **涉事软件与样本**：涵盖历史与实战案例中的 `Safari`（被 `Flashback` 篡改 `Info.plist`）、`Equation Group` OS X 植入体、`3CX` 应用内的木马化 `libffmpeg.dylib`、`CoreSymbolication` 与 Apple Sampling Tools（持有 `com.apple.system-task-ports` 权限，加载恶意 `libswiftDemangle.dylib`）、`Adobe Photoshop 2026`（`/Applications/Adobe Photoshop 2026/Adobe Photoshop 2026.app/Contents/MacOS/Adobe Photoshop 2026`，`Team ID: JQ525L2MZD`，`signing_id: com.adobe.Photoshop`）及其被劫持的 `@rpath` 依赖库 `libtbb.12.6.dylib`（合法库位于 `Contents/Frameworks/libtbb.12.6.dylib`，劫持库植入于 `Contents/MacOS/libtbb.12.6.dylib`）；文中另提及 `CreativeUpdate` 恶意软件借助可信云服务托管 C2，以及防御工具 `LuLu`、`Dylib Hijack Scanner`、`enumDylibs`、`dylibMonitor` 与系统 `eslogger`、`vmmap`。原文未披露具体样本 SHA-256 哈希。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：规避独立高危进程暴露与初始载荷投递

* **行为序列与强迫交互**：
  1. 攻击者不再仅以独立可执行程序落地运行（因 `ps aux`、Activity Monitor 或 `proc_listallpids` 极易枚举独立进程，且新进程访问敏感目录会直接触发 macOS TCC 授权弹窗引起警觉），而是将恶意载荷编译为动态库（`.dylib`）。
  2. 在不同实证攻击向量中，载荷通过以下方式进入终端：**Flashback** 通过挂马网页漏洞感染 OS X 用户；**3CX 供应链攻击** 将恶意代码直接木马化植入签名应用包内的 `libffmpeg.dylib`（甚至在初期通过了 Apple 公证）；**本地 Dylib 劫持与 SIP 绕过** 则将恶意 `.dylib` 放置于目标应用 `@rpath` 搜索优先路径或受控环境变量路径中。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：锁定高信任宿主进程与利用 `dyld` / 环境变量机制注入

* **行为序列与强迫交互**：
  1. **案例 1（`Flashback` 篡改 `Safari` 配置注入）**：恶意软件修改 `Safari` 的 `Info.plist` 文件，在其中写入指向恶意 `.dylib` 的 `DYLD_INSERT_LIBRARIES` 环境变量条目，使用户每次正常启动 `Safari` 时自动载入该动态库。
  2. **案例 2（`Equation Group` OS X 植入体环境变量清理特征）**：分析显示其在收到 C2 的 `"execute"` 指令后调用 `fork` 与 `execle` 启动子进程前会显式移除 `DYLD_INSERT_LIBRARIES`，印证了其存在通过 `DYLD_INSERT_LIBRARIES` 注入宿主进程的 dylib 变体（避免子进程重复被注入）。
  3. **案例 3（`3CX` `libffmpeg.dylib` 构造器自动执行）**：木马化的 `libffmpeg.dylib` 在 Intel 架构切片中植入构造函数（constructor），只要应用启动加载该库便自动触发恶意代码。
  4. **案例 4（`CodeColorist` 沙箱协同 `DEVELOPER_DIR` 绕过 SIP）**：攻击者先配置沙箱规则拒绝 Apple 合法采样工具（Sampling Tools，持有 `com.apple.system-task-ports` 权限）访问系统受保护路径下的官方 `libswiftDemangle.dylib`，迫使 `CoreSymbolication` 继续向下搜索并命中由攻击者控制的 `DEVELOPER_DIR` 环境变量路径，从而加载恶意 `libswiftDemangle.dylib`。
  5. **案例 5（`Adobe Photoshop 2026` `@rpath` 劫持）**：攻击者在 macOS 26 环境下将伪造的 `libtbb.12.6.dylib` 植入 `/Applications/Adobe Photoshop 2026/Adobe Photoshop 2026.app/Contents/MacOS/libtbb.12.6.dylib`，当用户正常启动长期驻留的 Photoshop 时，`dyld` 在解析 `@rpath` 依赖时优先命中该劫持库（早于 `Contents/Frameworks/libtbb.12.6.dylib`）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：免弹窗继承宿主身份、TCC 权限与任务端口特权

* **行为序列与强迫交互**：
  1. macOS 绝大多数安全边界（Entitlements、TCC 隐私授权、Endpoint Security 事件归因与 Network Extension 网络流归因）均以**进程（Process）**为最小粒度判定，不会向下区分究竟是进程内哪一个已加载 `.dylib` 发起的操作。
  2. 恶意 `.dylib` 一旦进入可信宿主地址空间，便彻底免于触发新的 TCC 授权弹窗：以劫持后的 Photoshop 为例，当恶意库读取用户此前已授予 Photoshop 访问权的敏感文件（如 `/Users/patrick/Documents/secret.txt`）时，系统底层 `eslogger open` 等遥测将其完全归因于 `Adobe Photoshop 2026`（`team_id: JQ525L2MZD`、`signing_id: com.adobe.Photoshop`）。
  3. 在 SIP 绕过案例中，恶意 `libswiftDemangle.dylib` 在持有 `com.apple.system-task-ports` 的 Apple 进程上下文中执行，从而可进一步获取受 SIP 保护进程的任务端口（task ports）以突破 SIP 限制。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：静默数据窃取、C2 回连穿透应用防火墙与 Load-Time 端侧拦截

* **行为序列与强迫交互**：
  1. **隐匿外联与载荷拉取**：在 3CX 案例中，恶意构造器启动后台线程从 C2 基础设施下载并执行第二阶段载荷；在 Photoshop 劫持场景中，恶意库发起外部网络请求时，诸如 `LuLu` 等基于 Network Extension 的应用防火墙看到的发起方依然是可信宿主 `Photoshop`，若 C2 托管在宿主本就频繁通信的可信云服务上（类似 `CreativeUpdate` 做法），即可绕过常规应用级放行规则。
  2. **三层端侧检测与拦截响应**：Objective-See 提出静态解析（`Dylib Hijack Scanner` 扫描 Mach-O `LC_LOAD_DYLIB`/`LC_RPATH` 多重命中）、运行时枚举（`proc_pidinfo` 配合 `PROC_PIDREGIONPATHINFO` 检索带 `VM_PROT_EXECUTE` 的文件映射，识别同库双路径及签名差异）以及加载时授权阻断（利用 Endpoint Security 的 `ES_EVENT_TYPE_AUTH_MMAP`，在 Photoshop 加载未匹配 `Team ID` 的 `MacOS/libtbb.12.6.dylib` 前直接拒绝映射，阻止恶意代码进入可执行内存）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Endpoint Security 文件事件归因盲区实测输出（`eslogger` 视角）**：
  ```json
  # eslogger open
  {
     "event": {
        "open": {
           "file": {
              "path": "/Users/patrick/Documents/secret.txt"
           }
        }
     },
     "process": {
        "executable": {
           "path": "/Applications/Adobe Photoshop 2026/Adobe Photoshop 2026.app/Contents/MacOS/Adobe Photoshop 2026",
           "team_id": "JQ525L2MZD",
           "signing_id": "com.adobe.Photoshop"
        }
     }
  }
  ```
* **静态 `@rpath` 多重候选劫持检测逻辑（`Dylib Hijack Scanner`）**：
  ```objc
  //iterate over all dependencies
  for(NSString* dependency in binary.parserInstance.binaryInfo[KEY_LC_LOAD_DYLIBS]) {
     int dylibCount = 0;

     //skip non-rpath'd dependencies
     if(![dependency hasPrefix:@"@rpath"]) {
        continue;
     }

     //check all run-path directories
     for(NSString* runPath in binary.parserInstance.binaryInfo[KEY_LC_RPATHS]) {
        //build full path
        path = [runPath stringByAppendingPathComponent:
                [dependency substringFromIndex:@"@rpath".length]];

        //does it exist?
        if([NSFileManager.defaultManager fileExistsAtPath:path]) {
           dylibCount++;
        }

        //more than one dylib with the same name?
        if(dylibCount == 2) {
           //potential hijack!
        }
     }
     ...
  ```
* **免 `task_for_pid` 运行时远程进程已加载动态库枚举代码（`enumDylibs` / `proc_pidinfo`）**：
  ```objc
  #import <libproc.h>
  #import <Foundation/Foundation.h>
  #import <mach/mach_time.h>

  NSArray* getLibraries(pid_t pid) {
      NSMutableSet* dylibs = [NSMutableSet set];
      struct proc_regionwithpathinfo region;
      uint64_t addr = 0;
      int ret;

      while ((ret = proc_pidinfo(pid, PROC_PIDREGIONPATHINFO, addr,
                                 &region, PROC_PIDREGIONPATHINFO_SIZE)) == PROC_PIDREGIONPATHINFO_SIZE) {
          if(region.prp_prinfo.pri_protection & VM_PROT_EXECUTE) {
              if(region.prp_vip.vip_path[0] != 0) {
                  NSString* path = [NSString stringWithUTF8String:region.prp_vip.vip_path];
                  if(0 != path.length) {
                      [dylibs addObject:path];
                  }
              }
              else {
                  //maybe JIT region?
                  printf("found 'VM_PROT_EXECUTE' mapping at 0x%llx, but has no path\n",
                         region.prp_prinfo.pri_address);
              }
          }
          addr = region.prp_prinfo.pri_address + region.prp_prinfo.pri_size;
      }
      return [dylibs allObjects];
  }
  ```
  在被劫持的 Photoshop 进程上执行 `./enumDylibs $(pgrep Photoshop)` 可同时暴露出劫持路径 `/Applications/Adobe Photoshop 2026/Adobe Photoshop 2026.app/Contents/MacOS/libtbb.12.6.dylib` 与 Adobe 合法签名路径 `Contents/Frameworks/libtbb.12.6.dylib`。
* **加载时拦截方案（`ES_EVENT_TYPE_AUTH_MMAP` 与 `dylibMonitor` 输出）**：
  ```c
  const es_event_mmap_t* mmap = &message->event.mmap;

  if(mmap->protection & VM_PROT_EXECUTE) {
      //extract path from mmap->source->path
      //inspect/scan the mapped file
  }
  ```
  实测 `dylibMonitor` 拦截日志：`New ES event: ES_EVENT_TYPE_AUTH_MMAP (Permission: VM_PROT_EXECUTE)`，`Mapping Path: /Applications/Adobe Photoshop 2026/Adobe Photoshop 2026.app/Contents/MacOS/libtbb.12.6.dylib`，判定 `Team ID mismatch, will deny!!` 后通过 `es_respond_auth_result` 在 `deadline` 到期前拒绝映射（macOS 27 进一步新增超时 fail-open / fail-closed 控制接口；针对匿名内存注入或后续改写页面保护属性，则需协同订阅 `ES_EVENT_TYPE_AUTH_MPROTECT` / `ES_EVENT_TYPE_NOTIFY_MPROTECT`）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Detecting (Evil) Dylibs - Objective-See](https://objective-see.org/blog/blog_0x89.html)

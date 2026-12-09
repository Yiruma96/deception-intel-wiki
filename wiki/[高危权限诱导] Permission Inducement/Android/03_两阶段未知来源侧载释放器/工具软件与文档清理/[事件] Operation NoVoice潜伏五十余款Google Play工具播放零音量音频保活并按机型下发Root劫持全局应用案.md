# [事件] Operation NoVoice潜伏五十余款Google Play工具播放零音量音频保活并按机型下发Root劫持全局应用案

* **攻击类型**：移动应用商店隐蔽投毒与无交互系统级 Rootkit 植入（通过零异常权限的常规工具应用绕过商店审核与用户戒心，借助多态图像解密、零音量媒体播放保活及按设备指纹精准下发内核漏洞利用链覆写系统核心库，实现对全机联网应用与会话的持久化注入劫持）
* **活跃时间与地区**：2026 年 3 月（McAfee Labs 公开披露，披露时 C2 基础设施仍处于活跃状态；所捕获的 22 个内核利用二进制针对 Android 2016–2021 年历史已修补漏洞，安全补丁级别早于 `2021-05-01` 且不再接收系统更新的 Android 7 及更早版本设备受持久化 Rootkit 威胁最为严重） · 全球范围（高发感染地区集中于尼日利亚、埃塞俄比亚、阿尔及利亚、印度、肯尼亚等老旧低端机型较为普遍的区域；原生门控库内硬编码排除了北京与深圳地理围栏内的设备） · Google Play 累计查获 **50 余款**涉事应用（下架并封禁关联开发者账号），总下载量达 **230 万次以上（2.3 million+）**
* **涉事软件与样本**：
  * **恶意家族与归因**：`Operation NoVoice`（McAfee 检出名 `Android/NoVoice`）；因其在系统属性中写入标记 `os.config.ppgl.status` 并采取替换 `libandroid_runtime.so` 的持久化架构，与 `Android.Triada.231` 变种共享核心技术特征与工具链。
  * **C2 与载荷托管基础设施**：`fcm[.]androidlogs[.]com`（初始注册）、`stat[.]upload-logs[.]com`（主 C2：插件分发、设备签到、提权匹配与结果上报）、`config[.]updatesdk[.]com`（主 C2 备用节点）、`download[.]androidlogs[.]com` 与 `logserves[.]s3-accelerate[.]amazonaws[.]com`（提权二进制托管与 S3 加速 CDN）、`prod-log-oss-01[.]oss-ap-southeast-1[.]aliyuncs[.]com`（阿里云 OSS 托管 `BufferB` 任务模块）、`api[.]googlserves[.]com`（`PtfLibc` 外传端点及断联 3 天后凌晨 1–4 点激活的备用域清单接口），以及其余关联 C2 域名：`api.uplogconfig[.]com`、`avatar.ttaeae[.]com`、`awslog.oss-accelerate.aliyuncs[.]com`、`check.updateconfig[.]com`、`config.googleslb[.]com`、`dnskn.googlesapi[.]com`、`log.logupload[.]com`、`sao.ttbebe[.]com`、`upload.crash-report[.]com`、`nzxsxn.98kk89[.]com`、`98kk89[.]com`。
  * **核心载荷组件**：伪装融入的包体模块 `com.facebook.utils`、PNG 隐写衍生体 `enc.apk` / `h.apk`、原生门控库 `libkwc.so`、环境检验包 `sec.jar`、插件框架 `hex.jar`（内含 `kuwo` 包名体系）、编排插件 `rt`（内嵌静音音频资源 `R.raw.novioce`）、提权脚本包 `security.jar`、Rootkit 安装器 `CsKaitno.d`（包含 ARM32/ARM64 系统库钩子 `asbymol` 与 `bdlomsd`、字节码修补工具 `jkpatch` 及守护进程 `watch_dog`）、双通道内存载荷 `BufferA` / `BufferB`（寄生在被覆写的 `libandroid_runtime.so` 与 `libmedia_jni.so` 中）以及 WhatsApp 会话克隆任务模块 `PtfLibc`。
  * **Google Play 载体应用样本（McAfee Labs 披露的 50 组 SHA-256 与包名）**：
    * `03e62ac5080496c67676c0ef5f0bc50fc42fc31cf953538eda7d6ec6951979d8`（`com.filnishww.fluttbuber.storagecleaner`）
    * `066a096a3716e02a6a40f0d7e6c1063baecbebc9cbcc91e7f55b2f82c0dad413`（`com.wififinder.wificonnect`）
    * `0751decd391fa76d02329b0726c308206e58fc867f50283aa688d9fe0c70e835`（`com.wuniversal.lassistant`）
    * `07a9d41c1c775def78a017cf1f6e65266382e76de0f05400b3296e2230979664`（`com.dynamicpuzzle.cvbfhf`）
    * `0f28c49b24070a36dec09dd9d4b768e1ef6583b4891eca2e935a304ce704fcce`（`com.wgoddessg.sgallery`）
    * `106edd06b6961c3d38edfefd2869ee05285f11b68befe145b124794d0e79e766`（`com.crazycodes.blendphoto`）
    * `183e9174e51786be77d1341bcf7f05514f581823532028119c5844a8a5111848`（`com.colorbrickelim.inationl`）
    * `1e0376330ff9e97f798870da8433c81e39f3591c82497ca1f6b5f00878d0221a`（`com.crazycodes.photomotion`）
    * `1e7fe0ae7546162f23ff4f6e570f51b38562bf4f0ffd9305533b43d19574be38`（`com.swiftc.tcleans`）
    * `1e8b048c8d32662f340787893d9ca824b039c14fb91bcc16e185a8bb872e0b80`（`com.mybatice.googcomlayou.phonecleaner`）
    * `224e2395d3df96cf19e0b7be9731452da5b568026d81bd0981e48893f6a66859`（`com.glamorousg.sgoddesslys`）
    * `2c2c965f3d091693bc6906fc2ed8d03ffccb84e0665841f2d073c2f0a09261bc`（`com.myapps.gooble.mobile1.maxclean`）
    * `30504104f232a990f8226ff746b1718aafb727ce111d5a538962cc5e06c4259a`（`com.mybatice.smartersleep.junkfiles`）
    * `3937b0bec287662fd82fca4693c8b3619b8c61eca7fe6efa7540c1ae291f8759`（`com.crazycodes.beautycam`）
    * `4830a985f064974e6b5d19ae95d645d01fb57edd975a4fce5a1453c2ada70d4e`（`com.khanbro.gamestation`）
    * `4f7825647bab001298f768302d0eeb6e0d639d401dc8b5bf60a4b9841a93c980`（`com.wBoothCash_18748294`）
    * `4fbf1906fe02745cbf0350563440e9a05d19cd4a27c4fb6b67436392a18a0cd4`（`com.steppay.yrewards`）
    * `54224288aa9fa3d4281fb91ad7b202fbc3e5708b173e319b6b450ad15bcdab43`（`com.scleanm.nmastery`）
    * `594521e642fee75d474d8d0be839ebe9341f30196b19555882499145bf00746b`（`com.qwalkingr.grewards`）
    * `721d92d30fbb90fe643507055baa4cce937c8659f1520be1bbce7f9669af6f84`（`com.modes2048.gamepro`）
    * `7d90ee0be5eb63fbaa6839efdd6217b482576b1bab553731cac0b55f2fa1e6fa`（`com.jkesogeop.classicsudo`）
    * `7f00991e63154a79ea220b713fcfb2ef8b8db923a75366a61e9bc30d9c355274`（`com.glamorousg.sgoddesslys`）
    * `8cd77df7cf2242105b12297071ad1d11e91264f9de311d1b082666da19134476`（`com.wtoolboxp.xpro`）
    * `974a5d005d3cfe4c63bd7a46ca72c6716c6c6de397d2e3e19b1730def31f7825`（`com.systmapp.mobile1.cleanmanager`）
    * `98819230a6c3f5092517ada9652e9156e338acc27d29e4647b3cb69cddb668cb`（`com.crazycodes.airvpn`）
    * `98db4904c3299b8ac383dd177c3cde87af25c088df1988f484427aab3b5c4e0d`（`com.wlifetoolp.lpro`）
    * `9b9f55c4a68385e4a739c7d11159c9b4ab006660142331e8bdc477b5eba62aad`（`com.ulifea.eassistants`）
    * `a02694b5de7a8a6ef3024d53e54a54a676f992bfa1e070f07827ab9b5dd1365c`（`com.priceper.km`）
    * `a1e77c148f190b6bfdd40ce657722e902a31cedecab669dd6f78f38b6b18ddf7`（`crazycodes.notes.app`）
    * `a430123efe9611f322fbc3c459fc5ec13abbb0def88ba3ec56a05a361a51a9ac`（`com.gbversion.gbplus.gblatestversion`）
    * `ab6365bf7e6c7fba6867b44a80e8bf653c7b66ff91204ee3e2981b6532fea7ee`（`com.snowfindthesame.samethesnowswe`）
    * `b4438ac1694e3a08a994750a7ac76399c48d5d3446e90ebebbea1f8694bf3dd5`（`com.guidely.earningapp`）
    * `b8087e3535d395210b80637be35da6ae8e10450b6fb87de62a284d5d7397cd17`（`com.shcoob.groobe.timebuke`）
    * `bf47dc1577c8b862c4e849a7ce52e143239f2f7274421befa902baf4bd1c4a19`（`com.wlifet.etoolbox`）
    * `c332166f720e4d2f6f9b59993559df05281e7d2fbd56f90a7f2399a0ac620295`（`com.ebitans.tenstarbd`）
    * `c509a98d0823add0c1440a7b043586eb5a8069fbb776ca36252f5b7653c92cb7`（`com.whabitn.tnotes`）
    * `c517b26dfc8ffd5de7f49966ff3391475f80299ebc6ad9988bf166029cf76c91`（`com.filnishww.fluttbuber.storagecleaner`）
    * `cf945c433aa80120be10566b9f1ae88e043f96872996f599b75bb57c74248e56`（`com.mfunt.ttetris`）
    * `d72d96c6f299fe961dd98655e0468e45ed3ac03df0cfa499e27d4c399e304500`（`com.wififinder.wificonnect`）
    * `db1168f2cb3b25ef65e06eb4e788ddda237a428fbce0725de1e9d70b36e96833`（`com.whomea.eassistan`）
    * `ddc4da4c63c8bc7df53c3c7fe350b56ad31f313c7d95b472dc45a9fcf85273f0`（`com.mi2048nig.game`）
    * `df00753933359d7369668eddeb0dc2565f075c78e4b46f3cabd2e8ff31eda42e`（`com.sportscash.xyz`）
    * `e32c8a869585c107ccd1586b5edebc1d8eaa18017c2dd39b6267eec4db7f7410`（`com.biopops.mathly`）
    * `e5b8d25ef612f0240ce28fbffd550fd4e0b9abdbf325e3ff85718e8312b70c2b`（`com.wdailyn.anova`）
    * `e5f3aa5ef6b5b5fa94a921b55f52aa2c1011486b7370f1585deb6d571325ebcb`（`com.khan.pregnancyexercise`）
    * `ec79443aa53864e4d322b8fa8fd4aad0ef878221f01e7d32512694ba24992aee`（`com.merge2048joy.joy`）
    * `f654c5f926ebfcded4c0d07590972536280454e2501dc8a525390402fa945ff1`（`com.kgoddessv.svibe`）
    * `f7c664ea66c43a82801ed7da23369af1e285857c1a4bf200147b716715f09d3f`（`com.chall2048enge.game`）
    * `fc3b06c36feb38ed62f3034e428e814d6e1ac06ec1569ea22428374b8d15d848`（`com.jekunotesimple.notesimple`）
    * `fd62c2bfa2277eff8787926f9976aa4a11235a18a9a543ced71a509c6ebf2bf2`（`com.game.ludoplay`）

---

### 攻击链路完整还原

#### 阶段 1：官方商店正常软件伪装与零异常权限信任建立

* **行为序列与强迫交互**：
  1. 攻击者将 50 余款伪装为手机存储清理、Wi-Fi 连接、益智拼图/2048 游戏、笔记、健身与相册美图工具的应用上架至官方 Google Play 商店，清单不申请任何异常高危权限，仅包含 Firebase、Google Analytics、Facebook SDK 与 AndroidX 等常规三方库。
  2. 用户无需任何侧载操作即可直接从官方商店下载并打开应用；前台所有功能均可正常运作，界面无异常提示或诱导授权弹窗，从而彻底消除受害者戒心。
* **真实诱骗原话 / 界面文案**：原文未披露面向受害者的额外弹窗或欺诈话术（以官方商店常规工具身份与正常可用功能建立信任；仅当系统版本或校验未通过时在内部日志记录伪装成 Facebook SDK 的报错 `"FacebookSdk: Failed in initStore."`）。

#### 阶段 2：多态 PNG 图像解密、15 项门控校验与零音量音频保活

* **行为序列与强迫交互**：
  1. 应用一经开启，注入在 Facebook SDK 初始化路径及被篡改 `com.facebook.utils` 中的代码即自动触发，先核查设备是否已被处理过及系统版本（多数样本限定 Android 12L 及以下，部分变种跳过版本校验）。
  2. 通过校验后，代码读取 `assets` 目录下一张外观完全正常的 PNG 图片，剥离并解密隐藏在 `IEND` 结束标记之后、以魔数 `CAFEBABE` 起始的载荷 `enc.apk` 生成 `h.apk` 加载至内存，并抹除全部中间临时文件。
  3. `h.apk` 载入原生库 `libkwc.so` 并核对宿主包名与签名证书，随后解密执行内嵌门控包 `sec.jar` 开展 **15 项反分析校验**（涵盖模拟器、Root 标识、调试器、VPN/代理、Xposed 钩子及基于 GPS 坐标范围排除北京与深圳区域的地理围栏；其中针对 Gionee 设备跳过除地理围栏外的所有检查，针对 Meizu 设备走独立分支）。
  4. 门控通过后，`libkwc.so` 加载 `hex.jar` 启动基于 `kuwo` 包体系的插件框架并每 60 秒向 `stat[.]upload-logs[.]com` 心跳签到（更新载荷同样伪装为图像并借响应字段 `warningIcon` 下发地址）。首发编排插件 `rt` 初始化 `MediaPlayer` 循环播放内嵌的零音量静音音频 `R.raw.novioce`，滥用 Android 媒体播放豁免权维持前台服务持久存活而不引发用户察觉。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段针对用户的文字交互（全程于后台静默完成，通过零音量音频播放与伪装图标字段名 `warningIcon` 规避系统冻结与人工审计）。

#### 阶段 3：设备深度画像与按机型精准匹配提权

* **行为序列与强迫交互**：
  1. 编排插件 `rt` 采集 **30 余项**设备指纹（硬件型号、内核版本、已安装应用列表及当前 Root 状态等）回传 C2；若设备尚未 Root，则下载调度插件 `security.jar`。
  2. `security.jar` 向服务器发送芯片组、内核版本与安全补丁日期，服务端据此从 CDN（`download[.]androidlogs[.]com` / `logserves[.]s3-accelerate[.]amazonaws[.]com`）精准下发匹配该设备软硬件的内核漏洞利用二进制（McAfee 共捕获 **22 个**漏洞利用程序，其中三阶段联合利用涵盖 IPv6 UAF 内核读、Mali GPU 驱动内核读写及凭证修补与关闭 SELinux）。
  3. 在执行任何提权代码前，`security.jar` 已先将加密的 Rootkit 安装器 `CsKaitno.d` 落盘；待内核利用获取关闭 SELinux 的 Root Shell 后，立即调用 `CsKaitno.d`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：系统共享库覆写、框架修补与自愈看门狗持久化

* **行为序列与强迫交互**：
  1. `CsKaitno.d` 清理可能存在的竞争对手 Rootkit 文件后，解出 ARM32/ARM64 钩子库 `asbymol` 与 `bdlomsd`、字节码修补器 `jkpatch` 及守护进程 `watch_dog`。
  2. 安装器将系统分区重新挂载为可写，备份并替换所有 Android 应用共同依赖的原生核心库 `libandroid_runtime.so` 与 `libmedia_jni.so` 为恶意包装器（wrapper），随后运行 `jkpatch` 直接修改磁盘上预编译的框架字节码形成双层冗余。
  3. 为抵抗重启与清除，安装器替换系统崩溃处理程序为 Rootkit 启动器、植入恢复脚本并在系统分区保留提权备份；同时拉起每 **60 秒**巡检一次的 `watch_dog` 进程——发现任何组件缺失即自动重装，反复失败时强制重启设备以保持生效。最后写入系统属性 `os.config.ppgl.status` 标记设备已被攻陷，在次日或下次重启由 `zygote` 将被篡改库加载至全机进程。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 5：全局进程双通道注入与 WhatsApp 会话克隆窃取

* **行为序列与强迫交互**：
  1. 设备重启后，随 `zygote` 孵化的每一个应用均自动继承被替换的 `libandroid_runtime.so`，并在内存中动态拼装内嵌的两个后渗透模块 `BufferA` 与 `BufferB`（加载后立即从磁盘擦除残留痕迹）：
     * `BufferA`：仅在系统包安装器（Package Installer）进程内激活，可静默安装或卸载任意应用。
     * `BufferB`：在设备上每一个具备联网权限的应用进程内激活，运行双加密通道独立与 C2 通信；若主备域名全部失联超过 3 天，将在凌晨 1–4 点自动联系 `api[.]googlserves[.]com` 拉取新域名列表。
  2. 当用户打开如 `WhatsApp` 等高频社交应用时，`BufferB` 从阿里云 OSS 拉取并执行任务插件 `PtfLibc`，复制 WhatsApp 加密数据库，提取 Signal 协议身份密钥、注册 ID、最新签名预密钥及手机号、推送昵称、国家码、Google Drive 备份账号等 12 项本地关键键值，多轮加密外传至 `api[.]googlserves[.]com` 后删除临时副本，使攻击者可在异地设备直接克隆受害者的 WhatsApp 会话；由于 Rootkit 已写入系统分区，老旧设备执行常规恢复出厂设置亦无法清除，必须整机重刷官方纯净固件。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **关键技术与对抗机制摘要（依据 McAfee Labs 技术分解）**：
  * **伪装注入点与零权限规避**：载体应用不申报异常权限，恶意入口隐匿于 `com.facebook.utils` 并挂靠在官方 Facebook SDK 初始化流程中；各阶段载荷拆分为多段动态下载，单文件不涵盖完整攻击链。
  * **PNG `IEND` 多态隐写**：将加密载荷 `enc.apk` 附加于常规 PNG 图像 `IEND` 结束块之后（以 `CAFEBABE` 魔数引导），图像渲染器正常显示图片而忽视尾随数据，避开常规资产文件静态排查。
  * **多层环境门控与区域豁免**：`libkwc.so` 验证宿主签名后通过 `sec.jar` 执行 15 项调试/沙箱/Hook 检出及北京、深圳 GPS 地理围栏规避（无定位权限时默认放行）；对金立（Gionee）与魅族（Meizu）机型设置差异化检测旁路。
  * **媒体播放豁免保活（`R.raw.novioce`）**：`rt` 插件通过 `MediaPlayer` 持续播放零音量静音音轨，利用 Android 对前台媒体播放服务的资源保活豁免机制规避后台查杀与休眠冻结。
  * **系统层双冗余驻留**：通过挂钩替换 `libandroid_runtime.so` / `libmedia_jni.so` 与 `jkpatch` 改写框架预编译字节码双轨并行，叠加每 60 秒自检的 `watch_dog` 守护与系统属性 `os.config.ppgl.status` 标记，实现跨重启与跨常规恢复出厂设置的持久化劫持。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Operation NoVoice: Android Malware Found in 50+ Google Play Apps Playing Zero-Volume Audio - McAfee](https://www.mcafee.com/blogs/internet-security/operation-novoice-android-malware-mcafee-research)
  * [Operation NoVoice Technical Breakdown: PNG IEND Polyglot & System Library Hijacking - McAfee Labs](https://www.mcafee.com/blogs/other-blogs/mcafee-labs/new-research-operation-novoice-rootkit-malware-android)

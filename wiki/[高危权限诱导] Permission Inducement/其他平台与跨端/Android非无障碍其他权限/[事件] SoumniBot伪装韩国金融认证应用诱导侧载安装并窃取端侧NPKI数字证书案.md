# [事件] SoumniBot伪装韩国金融认证应用诱导侧载安装并窃取端侧NPKI数字证书案

* **攻击类型**：金融欺诈 · 安卓银行木马（畸形清单绕过静态解析 + 后台静默窃取网银数字证书与短信）
* **活跃时间与地区**：2024 年 4 月披露 · 韩国（专门针对韩国移动金融用户） · 卡巴斯基与博通赛门铁克均已发布专项威胁通报（未披露具体感染数量与涉案金额）
* **涉事软件与样本**：
  * **恶意家族与安全厂商检出名**：`SoumniBot`（Kaspersky 检出：`Trojan-Banker.AndroidOS.SoumniBot`；Symantec 检出：`AdLibrary:Generisk`、`Android.Reputation.2`、`AppRisk:Generisk`）
  * **嵌入第三方库**：`trustdevice-android`（用于生成受害设备唯一标识 ID）
  * **已知样本 MD5 哈希**：
    * `0318b7b906e9a34427bf6bbcf64b6fc8`（利用无效 Manifest 大小混淆技巧）
    * `00aa9900205771b8c9e7927153b77cf2`
    * `b456430b4ed0879271e6164a7c0e4f6e`（利用无效压缩方式值混淆技巧）
    * `fa8b1592c9cda268d8affb6bceb7a120`（利用超长 XML 命名空间混淆技巧）
  * **远控基础设施（C&C）**：`https[://]google.kt9[.]site`、`https[://]dbdb.addea.workers[.]dev`（并内置硬编码默认 `mainsite` 与 `mqtt` 服务器地址作为回退）
  * **关键高敏资源与能力**：读取外部存储（`MediaStore.Files` 查询 `/NPKI/yessign` 目录下的 `.key` 与 `.der` 证书文件）、读取与代发 SMS 短信及 MMS 彩信、读取与增删通讯录、获取设备账户、照片、视频、已安装应用列表及控制铃声静音模式

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：目标定向与畸形安装包投递

* **行为序列与强迫交互**：
  1. 攻击者专门针对韩国移动用户开发 `SoumniBot` 安卓银行木马。根据既有情报摘要，该类攻击常通过仿冒韩国金融认证客户端诱导用户绕过应用商店进行侧载安装。
  2. 为规避端侧安全软件及人工逆向分析，攻击者在打包 APK（ZIP 归档）时系统性利用 Android 清单提取与解析流程的校验缺陷，对根目录 `AndroidManifest.xml` 实施三类畸形封装（无效压缩方法标记、虚标文件大小制造尾部覆盖数据、超长 XML 命名空间名称）。
  3. 上述畸形结构会导致遵循标准 ZIP/XML 规范的静态查杀引擎及 Google 官方 `apkanalyzer` 工具解析报错或内存溢出，而真实 Android 设备系统解析器仍会容错放行并正常完成安装。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体诱骗话术或仿冒安装页文案。

#### 阶段 2：首次启动初始化、隐藏桌面图标与远控配置拉取

* **行为序列与强迫交互**：
  1. 受害者完成安装并首次启动恶意应用后，木马首先向代码内硬编码的源服务器发起请求，拉取 `mainsite`（数据接收端）与 `mqtt`（指令订阅端）两项核心配置参数。
  2. 若源服务器因下线或网络原因未能返回参数，木马自动回退至代码中预置的默认服务器地址以保证远控链路可用。
  3. 随后木马启动后台恶意服务（若服务启动失败或被系统终止，每隔 **16 分钟**自动尝试重启一次），并在首次运行时**立即隐藏自身桌面应用图标**，降低受害者察觉并手动卸载的可能性。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体界面弹窗或提示文案。

#### 阶段 3：后台周期性隐私回传与 MQTT 远控指令驻留

* **行为序列与强迫交互**：
  1. 后台服务启动后，木马每隔 **15 秒**向 `mainsite` 服务器上传一次受害设备隐私数据，包括：公网 IP 地址及由此推断的国家/地区、通讯录列表、设备账户列表、SMS 短信与 MMS 彩信记录，以及调用 `trustdevice-android` 库生成的受害者唯一设备 ID。
  2. 同时，木马建立与 `mqtt` 服务器的长连接并订阅指令消息，支持实时接收并执行 14 类远控命令（指令编号 `0`、`1`、`2`、`3`、`4`、`5`、`8`、`24`、`30`、`41`、`42`、`99`、`100`、`101`）：
     * 隐私与资产侦察：上报已安装应用列表（指令 `24`）、独立拉取联系人列表（指令 `1`）、SMS/MMS 短信（指令 `3`）、照片与视频（指令 `5`），以及调试中的疑似通话记录回传指令（指令 `4`）。
     * 通讯录与短信操控：按名称删除指定联系人（指令 `2`）、新增联系人（指令 `30`），以及根据指令 `8` 中的 `data` ID 向 `mainsite` 换取指定文本并通过受害者手机对外发送短信。
     * 设备状态与干扰规避：读取铃声音量（指令 `41`）并静默开关手机静音模式（指令 `42`，`data=1` 开启静音、`data=0` 关闭静音），以防银行交易提醒或来电惊动受害者。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体界面文案。

#### 阶段 4：全盘搜索并打包窃取韩国网银 NPKI 数字证书

* **行为序列与强迫交互**：
  1. 当收到编号为 `0` 的核心远控指令时，木马先回传手机号、运营商等设备基础信息及木马版本号，继而上传受害者全部短信、联系人、账户、照片、视频及网银数字证书。
  2. 木马调用 `getAllBankingKeys(Context)` 方法查询外部存储媒体库（`MediaStore.Files.getContentUri("external")`），检索所有扩展名为 `.key` 或 `.der` 且路径包含 `/NPKI/yessign` 的文件。
  3. 一旦定位到韩国银行签发的 NPKI（National Public Key Infrastructure）客户端数字证书，木马将其所在目录整体压缩打包为 ZIP 归档并外传至 C&C 服务器。
  4. 攻击者利用窃得的 NPKI 公私钥数字证书，配合后台同步拦截的短信验证码，即可绕过韩国网银登录与交易确认认证机制，盗空受害者银行账户资金。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体诱骗话术。

---

### 真实样本静态逆向与代码对抗特征

#### 1. 三类 AndroidManifest.xml 畸形解析对抗手法（绕过 `libziparchive` 与 `apkanalyzer`）

* **手法一：无效压缩方式值（Invalid Compression method value，样本 `b456430b4ed0879271e6164a7c0e4f6e`）**
  * 标准 `libziparchive` 解压函数仅允许 `Compression method` 字段为 `0x0000`（STORED，未压缩）或 `0x0008`（DEFLATED，zlib 压缩），其余值均报错返回。
  * 但 Android 系统在清单提取备用路径中未严格校验该字段：只要值不等于 `0x0008`，即直接按未压缩数据读取。`SoumniBot` 将该字段设为非 `0x0008` 的非法值并写入未压缩的 `AndroidManifest.xml`，导致标准解包分析器判定文件损坏，而真机仍可正常安装。
* **手法二：虚标 Manifest 文件大小（Invalid manifest size，样本 `0318b7b906e9a34427bf6bbcf64b6fc8`）**
  * 在 ZIP 目录记录头中故意将未压缩的 `AndroidManifest.xml` 大小声明得远大于其实际字节数，使解包结果末尾混入后续归档内容形成尾部覆盖数据（overlay）。
  * Android 系统清单解析器会直接忽略有效载荷后的冗余数据，因此设备可照常解析安装；而 Google 官方工具 `apkanalyzer` 及严格解析器则无法处理该类畸形文件。
* **手法三：超长 XML 命名空间名称（Long namespace names，样本 `fa8b1592c9cda268d8affb6bceb7a120`）**
  * 在 `AndroidManifest.xml` 中写入超长字符串作为 XML 命名空间（namespace）名称，使人类分析员与自动化分析工具均难以阅读或因内存分配不足而崩溃，而 Android 系统底层清单解析器会完全忽略命名空间字段并照常运行。

#### 2. 遍历窃取韩国网银 NPKI 证书核心逆向代码（卡巴斯基披露）

```java
public static List getAllBankingKeys(Context context) {
    List list = new ArrayList();
    Cursor cursor = context.getContentResolver().query(
        MediaStore.Files.getContentUri("external"),
        new String[]{"_id", "mime_type", "_size", "date_modified", "_data"},
        "(_data LIKE '%.key' OR _data LIKE '%.der')",
        null,
        null
    );
    int index = cursor == null ? 0 : cursor.getColumnIndexOrThrow("_data");
    if (cursor != null) {
        while (cursor.moveToNext()) {
            String s = cursor.getString(index);
            if (!s.contains("/NPKI/yessign")) {
                continue;
            }
            Logger.log("path is:" + s);
            list.add(s);
            break;
        }
        cursor.close();
    }
    return list;
}
```

#### 3. MQTT 远控指令集完整映射

| 指令编号 | 功能描述 | 请求参数 |
| :--- | :--- | :--- |
| `0` | 上报设备信息（手机号、运营商等）与木马版本，随后上传全部短信、通讯录、账户、照片、视频及 `/NPKI/yessign` 网银数字证书压缩包 | — |
| `1` | 上传受害者联系人列表 | — |
| `2` | 删除设备上的指定联系人 | `data`：待删除联系人姓名 |
| `3` | 上传受害者 SMS 短信与 MMS 彩信 | — |
| `4` | 调试指令（预计在后续版本中替换为上传通话记录） | — |
| `5` | 上传受害者照片与视频 | — |
| `8` | 代发一条 SMS 短信 | `data`：向 `mainsite` 请求待转发短信正文的 ID |
| `24` | 上传已安装应用列表 | — |
| `30` | 在设备上新增联系人 | `name`：联系人姓名；`phoneNum`：电话号码 |
| `41` | 获取当前铃声音量级别 | — |
| `42` | 开启或关闭手机静音模式 | `data`：`1` 开启静音，`0` 关闭静音 |
| `99` | 响应 MQTT `ping` 请求返回 `pong` | — |
| `100` | 开启调试模式 | — |
| `101` | 关闭调试模式 | — |

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [SoumniBot: the new Android banker's unique techniques | Kaspersky Securelist](https://securelist.com/soumnibot-android-banker-obfuscates-app-manifest/112334)
  * [SoumniBot - Android banking malware | Broadcom Symantec](https://www.broadcom.com/support/security-center/protection-bulletin/soumnibot-android-banking-malware)

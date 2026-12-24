---
name: yaml-record
description: Read and write YAML in F# with YamlDotNet through CLIMutable records and one shared deserializer, then check required fields yourself because missing keys are read as null, instead of splitting lines on colons or matching keys with regular expressions. Use when writing or reviewing F# code that reads or writes YAML, such as configuration files or front matter.
user-invocable: false
---

# YAMLはYamlDotNetでレコードとの対応として読み書きする

F#でYAMLを読み書きするときは、
行を`:`で分けたり、キーを正規表現や自前のパーサで探したりせずに、
[YamlDotNet](https://github.com/aaubry/YamlDotNet)でF#のレコードとの対応として読み書きしてください。

`キー: 値`の行を分けるだけの処理は、YAMLとして正しい以下のような書き方を読み違えます。

- 引用符で囲んだ値と、その中の`:`や`#`。
- `|`や`>`で始める複数行の値。
- `[a, b]`のように1行で書いたリストと、字下げと`-`で書いたリスト。
- 行の途中から始まるコメント。

書く側も同じで、文字列を連結して組み立てると、
`:`や改行を含む値の引用符とエスケープを自分で正しく書くことになります。

YamlDotNetがまだ依存関係に無いことは、自前で解釈する理由にしません。
fsprojの`PackageReference`に追加してください。

JSONは[fsharp-tasuke:json-record](../json-record/SKILL.md)に従います。

## 読むための型

YAMLを読む先の型は、`CLIMutable`を付けた公開のレコードにします。
YamlDotNetは引数の無いコンストラクタで値を作ってから項目を書き込むので、
`CLIMutable`の無いレコードも、`private`にしたレコードも、読む時に失敗します。

項目の型は以下のように選びます。

- 書かれていなくてもよい項目は`option`型にします。
  書かれていなければ`None`になります。
- `int`や`bool`のような値型の項目は、必須でも`option`型で受けます。
  値型の欄は書かれていないと`0`や`false`になり、そう書かれた場合と区別できないためです。
- リストは配列で受けます。
  F#のリストも読めますが、書かれていない時に空のリストではなく`null`になり、
  パターンマッチや`List`の関数へ渡した所で`NullReferenceException`になります。
  配列も`null`になりますが、`Option.ofObj`で確かめられます。
- 判別共用体は読めません。
  文字列で受けて、読んだ後で判別共用体へ変換します。
  列挙型は、ケースの名前の文字列から読めます。

## 設定は1箇所に置く

デシリアライザは1つのモジュールに1つだけ作って、使い回します。
箇所ごとに作ると、キーの命名や未知のキーの扱いが箇所ごとにずれていきます。

```fsharp
open System
open YamlDotNet.Core
open YamlDotNet.Serialization
open YamlDotNet.Serialization.NamingConventions

/// 設定ファイルを読む設定。
let private deserializer: IDeserializer =
    DeserializerBuilder()
        .WithNamingConvention(HyphenatedNamingConvention.Instance)
        .WithDuplicateKeyChecking()
        .Build()
```

- `WithNamingConvention`は相手のYAMLのキーの形に合わせて、
  `CamelCaseNamingConvention`や`HyphenatedNamingConvention`や`UnderscoredNamingConvention`などを選びます。
  指定しないと、キーはレコードの欄の名前と同じPascalCaseでしか一致しません。
  レコードの欄の名前はF#の慣習通りのPascalCaseのままにします。
- レコードに無いキーは、既定で失敗になります。
  自分のプログラムだけが読む設定ファイルでは既定のままにして、キーの綴りの誤りに気付けるようにします。
  フロントマターのように他の道具が読む項目も並ぶ形式では、`IgnoreUnmatchedProperties`で読み飛ばします。
- 同じキーが2回書かれていると、既定では後に書かれた方が黙って使われます。
  `WithDuplicateKeyChecking`で失敗させます。

## 読んだ結果は自分で確かめる

YamlDotNetが返すレコードは、F#の型が約束することを満たしているとは限りません。

- 書かれていない項目は失敗にならず、`string`や配列の欄は`null`のまま返ります。
  `WithEnforceNullability`を付けても、書かれていない項目は検出されません。
  検出されるのは`null`と明示して書かれた項目だけで、`option`型の欄に書かれた`null`まで失敗になります。
- `int`や`bool`のような値型の欄は、書かれていないと`0`や`false`になります。
  キーだけを書いて値を書かなかった場合も同じです。
  `option`型で受けていれば、どちらも`None`になります。
- リストの要素も同じです。
  `-`だけを書いて値を書かなかった要素は、`string`の配列の中の`null`として返ります。
- 空の文書やコメントだけの文書は、レコードそのものが`null`として返ります。
- 値をどの型として読むかは、YAMLの書き方ではなく読む先の欄の型で決まります。
  `string`の欄へは`123`も`"123"`として読まれ、
  `bool`の欄へは`true`だけでなく`yes`や`on`も`true`として読まれます。

そこで、読むための型と、検証を済ませた型を分けます。
読むための型で受けた直後に必須の項目を確かめて、プログラムの他の部分へは検証を済ませた型だけを渡します。
`null`をそのまま渡すと、離れた所で`NullReferenceException`になります。

```fsharp
/// 設定ファイルのうち、読む項目。
/// YamlDotNetが引数無しで作ってから値を書き込むので、CLIMutableにする。
/// 書かれていない項目はnullやNoneとして読まれる。
[<CLIMutable>]
type RawSetting =
    { Name: string
      Port: int option
      Title: string option
      Tags: string array }

/// 検証を済ませた設定。
type Setting =
    { Name: string
      Port: int
      Title: string option
      Tags: string list }

/// YAMLとして読めなかった時の、行と桁と、YamlDotNetが返した理由。
exception SettingError of line: int64 * column: int64 * reason: string

/// 値が要るのに書かれていない項目の名前の一覧。
exception MissingValues of names: string list

/// YAMLの文字列を設定として読む。
/// YAMLとして読めない時はSettingErrorを、値が欠けている時はMissingValuesを送出する。
let parseSetting (yaml: string) : Setting =
    let raw =
        try
            deserializer.Deserialize<RawSetting> yaml
        with :? YamlException as error ->
            // 型の食い違いの理由は内側の例外にあり、外側のメッセージには現れない。
            let reason =
                match error.InnerException with
                | null -> error.Message
                | inner -> inner.Message

            raise (SettingError(error.Start.Line, error.Start.Column, reason))

    // 空の文書はnullとして読まれるので、何も書かれていない設定として扱う。
    let raw: RawSetting =
        if isNull (box raw) then
            { Name = null
              Port = None
              Title = None
              Tags = [||] }
        else
            raw

    let tags =
        raw.Tags |> Option.ofObj |> Option.map List.ofArray |> Option.defaultValue []

    // 書かれていない項目はnullやNoneのまま返るので、必須の項目はここで確かめる。
    // 利用者が一度に直せるように、最初の1件で止めずに全て集める。
    let missing =
        [ if String.IsNullOrWhiteSpace raw.Name then
              "name"
          if Option.isNone raw.Port then
              "port"
          // 値を書かなかったリストの要素もnullとして読まれる。
          if List.exists String.IsNullOrWhiteSpace tags then
              "tags" ]

    match missing, raw.Port with
    | [], Some port ->
        { Name = raw.Name
          Port = port
          Title = raw.Title
          Tags = tags }
    | _ -> raise (MissingValues missing)
```

読めなかった時は`YamlException`が送出されます。
文法の誤りも、未知のキーも、型の食い違いも同じ例外です。
位置は`Start`の`Line`と`Column`にあります。
型の食い違いでは、外側のメッセージは失敗したことしか伝えず、理由は`InnerException`にあります。
人に見せるときは、位置と内側の理由を取り出して伝えます。

文書の中のフロントマターは、区切りの行で切り出した中身だけを渡します。
区切りの行ごと渡すと、2つ目の`---`から後ろが別の文書として扱われて失敗します。
切り出す所は[fsharp-tasuke:parser-combinator](../parser-combinator/SKILL.md)に従います。

## 書く

書く側は`SerializerBuilder`で作ったシリアライザを、読む側と同じモジュールに置きます。
書くだけなら`CLIMutable`は要らず、欄はレコードで宣言した順に書かれます。

```fsharp
/// 設定ファイルを書く設定。
let private serializer: ISerializer =
    SerializerBuilder()
        .WithNamingConvention(HyphenatedNamingConvention.Instance)
        .ConfigureDefaultValuesHandling(DefaultValuesHandling.OmitNull)
        .WithQuotingNecessaryStrings(true)
        .Build()

/// 設定をYAMLの文字列にする。
let formatSetting (setting: Setting) : string = serializer.Serialize setting
```

- `None`と`null`は、既定では値が空の項目として書かれます。
  `ConfigureDefaultValuesHandling(DefaultValuesHandling.OmitNull)`で項目ごと省きます。
- `"true"`や`"123"`のような文字列は、既定では引用符を付けずに書かれます。
  YamlDotNetで`string`の欄へ読み戻せば同じ値に戻りますが、
  他の道具は真偽値や数値として読みます。
  `WithQuotingNecessaryStrings`で引用符を付けさせます。
  引数に`true`を渡さないと、`yes`や`on`のように古い仕様で真偽値になる文字列には付きません。
  `true`を渡すと、今度は`1e3`や`12e34`のような指数表記の文字列と、
  `089`のように`0`で始まり`8`か`9`を含む数字の文字列に付かなくなります。
  どちらでも、日付の形の文字列には付きません。
  ハッシュやID、0埋めの番号のように、どんな値でも文字列として読ませたい欄には、
  `[<YamlMember(ScalarStyle = ScalarStyle.DoubleQuoted)>]`を付けて、常に引用符で囲ませます。
  他の道具が読むファイルでは、書き出した結果をその道具に読ませて確かめます。
- 判別共用体は、ケースの名前ではなく内部のプロパティの並びとして書かれます。
  書く前に文字列へ変換します。

## 対象外

人が書いたYAMLを、コメントや書き方を保ったまま一部だけ書き換える処理には向きません。
レコードへ読んでから書き出すと、コメントも、引用符や字下げの書き方も失われます。

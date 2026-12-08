import Foundation
import Vision
import ImageIO
let mode = CommandLine.arguments[1]
let files=Array(CommandLine.arguments.dropFirst(2))
var results:[[String:Any]]=[]
for file in files {
 let t=DispatchTime.now().uptimeNanoseconds
 let req=VNRecognizeTextRequest()
 req.recognitionLevel = mode == "fast" ? .fast : .accurate
 let supported = try req.supportedRecognitionLanguages()
 req.recognitionLanguages = ["en-US", "zh-Hant"].filter{supported.contains($0)}
 req.usesLanguageCorrection = mode != "fast"
 do {
  try VNImageRequestHandler(url:URL(fileURLWithPath:file)).perform([req])
  let lines=(req.results ?? []).compactMap { $0.topCandidates(1).first }.map { ["text":$0.string,"confidence":$0.confidence] as [String:Any] }
  results.append(["file":URL(fileURLWithPath:file).lastPathComponent,"ms":Double(DispatchTime.now().uptimeNanoseconds-t)/1e6,"languages":req.recognitionLanguages,"lines":lines])
 } catch { results.append(["file":file,"error":String(describing:error)]) }
}
let output=try JSONSerialization.data(withJSONObject:results,options:[.prettyPrinted,.sortedKeys]);print(String(decoding:output,as:UTF8.self))

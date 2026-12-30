// swift face-center.swift <folder of NNNNN.jpg>
// Prints the median centre of the largest face across the frames, as fractions of the width and height (top-left origin).
// Use it for a take's "face" in the timeline JSON: extract a few frames first, e.g.
//   ffmpeg -i take.mov -vf fps=3,scale=540:960 -q:v 3 frames/%05d.jpg
import Foundation
import Vision
import ImageIO

let dir = URL(fileURLWithPath: CommandLine.arguments[1])
var xs = [Double](), ys = [Double]()
for name in try FileManager.default.contentsOfDirectory(atPath: dir.path).filter({ $0.hasSuffix(".jpg") }).sorted() {
    guard let source = CGImageSourceCreateWithURL(dir.appendingPathComponent(name) as CFURL, nil),
          let image = CGImageSourceCreateImageAtIndex(source, 0, nil) else { continue }
    let request = VNDetectFaceRectanglesRequest()
    try? VNImageRequestHandler(cgImage: image, options: [:]).perform([request])
    if let box = request.results?.max(by: { $0.boundingBox.width < $1.boundingBox.width })?.boundingBox {
        xs.append(Double(box.midX)); ys.append(1 - Double(box.midY))
    }
}
func median(_ v: [Double]) -> Double { let s = v.sorted(); return s.isEmpty ? .nan : s[s.count / 2] }
print(String(format: "%d frames with a face · face [%.3f, %.3f]", xs.count, median(xs), median(ys)))

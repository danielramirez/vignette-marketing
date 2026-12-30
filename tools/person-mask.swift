// swift person-mask.swift <folder of NNNNN.jpg>
// Writes NNNNN.mask.png beside each frame: the person, white on black, from macOS Vision's person segmentation.
// The reel uses it to put titles and photos on the wall behind Daniel.
import Foundation
import Vision
import CoreImage
import ImageIO

let dir = URL(fileURLWithPath: CommandLine.arguments[1])
let context = CIContext()
let request = VNGeneratePersonSegmentationRequest()
request.qualityLevel = .accurate
request.outputPixelFormat = kCVPixelFormatType_OneComponent8

let frames = try FileManager.default.contentsOfDirectory(atPath: dir.path).filter { $0.hasSuffix(".jpg") }.sorted()
for name in frames {
    try autoreleasepool {
        let url = dir.appendingPathComponent(name)
        guard let source = CGImageSourceCreateWithURL(url as CFURL, nil),
              let image = CGImageSourceCreateImageAtIndex(source, 0, nil) else { return }
        try VNImageRequestHandler(cgImage: image, options: [:]).perform([request])
        guard let mask = request.results?.first?.pixelBuffer else { return }
        let out = dir.appendingPathComponent(String(name.dropLast(4)) + ".mask.png")
        try context.writePNGRepresentation(of: CIImage(cvPixelBuffer: mask), to: out, format: .L8, colorSpace: CGColorSpaceCreateDeviceGray())
    }
}

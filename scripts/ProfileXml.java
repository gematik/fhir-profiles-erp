import java.nio.file.Files;
import java.nio.file.Path;
import org.hl7.fhir.r4.formats.IParser.OutputStyle;
import org.hl7.fhir.r4.formats.JsonParser;
import org.hl7.fhir.r4.formats.XmlParser;

// Use the Publisher's R4 model for ordering, primitive extensions and nested resources.
class ProfileXml {
    public static void main(String[] args) throws Exception {
        var json = new JsonParser();
        var xml = new XmlParser().setOutputStyle(OutputStyle.PRETTY);
        for (String file : args) {
            var resource = json.parse(Files.readAllBytes(Path.of(file)));
            var bytes = xml.composeBytes(resource);
            if (!resource.equalsDeep(xml.parse(bytes))) {
                throw new IllegalStateException("FHIR XML round trip failed for " + file);
            }
            Files.write(Path.of(file + ".xml"), bytes);
        }
    }
}

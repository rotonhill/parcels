import json
import sys

# Additional whole features.
ADDED_FEATURES = [{
    "type":"Feature",
    "properties": {
        "ParcelID":"OriginalReynoldsFarm",
        "YearBuilt": 1922,
        "valid_from": 1922,
        "valid_to": 1957,
        "Location":"Original Reynolds Farms and Distillery",
        "StreetName": "Scribner",
        "StreetNum": "76",
        "Notes": f"""
        This was approximately the original site of the Reynolds Farms Nursery. The
        Reynolds family also operated a cider mill and distillery here. After the repeal
        of the 18th Amendment, Reynolds was the first <i>legal</i> distillery in Norwalk,
        producing 600 cases weekly.<p>
        When I-95 came through in the late 1950s Stephen Reynolds retired and the business
        was purchased by
        <a href="https://www.reynoldsfarms.net/our-story">a former employee who moved it
        to the present location on Richards Ave</a>.
        """,
    },
    "geometry":{
        "type":"Polygon",
        "coordinates":[[
            [-73.4359055, 41.1018789],
            [-73.43602,   41.100774],
            [-73.4345823, 41.1009411],
            [-73.4345108, 41.1019328],
            [-73.4359055, 41.1018789]]]
    }
},
{
    "type":"Feature",
    "properties": {
        "ParcelID":"TraendlyGreenhouses",
        "YearBuilt": 1912,
        "valid_from": 1912,
        "valid_to": 1960,
        "Location": "Traendly & Schenck Greenhouses",
        "StreetName": "Flax Hill Rd",
        "StreetNum": "466",
        "Notes": f"""
                 Traendly & Schenck were the largest supplier of flowers to New York City, all
                 grown in 50 greenhouses on either side of Five Mile River in Norwalk and Darien.
                 Traendly operated from about 1912 or so until the late 1950s. When they shut down
                 the greenhouses they tried to sell this land to Sperry-Rand for a manufacturing
                 facility, but their bruising 3-year attempt to re-zone the area was ultimately
                 overturned due to fierce opposition from the local community.
                 """
    },
    "geometry":{
        "type":"Polygon",
        "coordinates":[[
            [-73.4490272, 41.0875292],
            [-73.4480186, 41.0860844],
            [-73.4470745, 41.0844886],
            [-73.4471389, 41.0836368],
            [-73.4467885, 41.082785],
            [-73.4455618, 41.0832325],
            [-73.4442922, 41.0840682],
            [-73.4441992, 41.0849847],
            [-73.4454581, 41.0864187],
            [-73.4476611, 41.0879821],
            [-73.4490272, 41.0875292]]]
    },
},
{
    "type":"Feature",
    "properties": {
        "ParcelID":"HadikField",
        "YearBuilt": 1922,
        "valid_from": 1922,
        "valid_to": 1926,
        "Location": "Hadik Field",
        "StreetName": "HADIK PARKWAY",
        "StreetNum": "1",
        "Notes": f"""
        In 1922 Joseph Hadik built a baseball field here, complete with a 600-person grandstand.
        This was the home field of the Springwoods, who played City League rivals Wiltons, the
        Knights of Columbus, and the Lockwoods. Games sometimes attracted 3,000 spectators.
        One memorable exhibition involving local boy
        <a href="https://www.thehour.com/sports/article/Yesterday-s-Stars-Norwalk-s-Ole-Olsen-once-8169443.php">
        Art 'Ole' Olsen</a>, then with the Detroit Tigers, drew a crowd of 5,000.<p>
        The facility also hosted football, amateur boxing, and fireworks shows.<p>
        The field had a short life, however, because Hadik began developing houses on the site.
        Hadik was an aviation enthusiast and one of the developers of the Norwalk Airport on
        West Rocks Rd. He named nearby Aviation Court to reflect his interest in aviation, not,
        as is sometimes believed, because there was ever meant to be an airfield on this site.
        """
    },
    "geometry":{
        "type":"Polygon",
        "coordinates":[[
            [-73.4341777, 41.0918379],
            [-73.4330218, 41.0905128],
            [-73.4326111, 41.0907245],
            [-73.4318746, 41.091002],
            [-73.4315147, 41.0912173],
            [-73.4322014, 41.0916909],
            [-73.4327986, 41.0916269],
            [-73.4331498, 41.0922507],
            [-73.4334204, 41.0921791],
            [-73.4341777, 41.0918379]]]
    }
},
{
    "type": "Feature",
    "properties": {
        "ParcelID": "ConnecticutPotatoChips",
        "YearBuilt": 1927,
        "valid_from": 1927,
        "valid_to": 1986,
        "Location": "Post Road",
        "StreetName": "POST ROAD",
        "StreetNum": 255,
        "Notes": f"""
        The Connecticut Potato Chip factory was located here from 1927 until 1960.
        In addition to making and distributing bags of potato chips, the company also
        sold fruit and vegetables and, starting in 1937, beer, cider and liquor.
        <p><img src="images/chips.png" alt="Connecticut Potato Chips Ad" width="280"></p>
        <p>
        From about 1960 to 1985 the building was a Handyman Lumber store. The CVS
        that's currently on this lot was built in 2013.
        """
    },
    "geometry":{
        "type":"Polygon",
        "coordinates":[[
            [-73.4358494, 41.1023716],
            [-73.4358816, 41.102121],
            [-73.4349303, 41.1021547],
            [-73.4348498, 41.1028035],
            [-73.4358494, 41.1023716]]]
    }
}]

# Property key used to identify each feature
ID_FIELD = "ParcelID"

# Define manual overrides of feature.properties, keyed by ParcelID
EDITS = {
    # 1 Westview
    "5-73B-7-0": {
        "Notes": f"""
        Until the late 1970s the address of this house was 385 Flax Hill Rd.
        """
    },
    # 2 Westview
    "5-73B-19-0": {
        "Notes": f"""
        This house originally faced the opposite direction, and opened onto Flax
        Hill Road. In older directories the address of this house was 385 Flax Hill,
        and then 353 Flax Hill after the numbering was revised in about 1950.
        """
    },
    # 3 Westview
    "5-73B-11-0": {
        "Notes": f"""
        When the original owners of this house sold it in 1944, they referred to it
        as "Spicewood".
        """
    },
    # 4 Westview
    "5-73B-18-0": {
        "YearBuilt": 1931,
        "valid_from": 1931,
        "Notes": f"""
        In the late 1940s, <a href="https://www.rotonhill.com/mainframes">Philip Scribner
        Rand</a> (1906-1995) lived here with his family. Rand was the much-younger brother
        of James Rand, the Chairman of Remington-Rand. Philip also worked at the company,
        as an engineer. He was interested in radio interference and Ham radio (W1DBM), and
        while he lived here there was a tall antenna in the side yard.
        """
    },
    # 5 Westview
    "5-73B-8-0": {
        "YearBuilt": 1916,
        "valid_from": 1963,
        "Notes": f"""
        The oldest home on Westview was built here in about 1916 by Edward & Sarah Lagerin.
        Edward was a house painter and paperhanger whose parents lived nearby on Flax Hill
        Road. When the Lagerins died in the mid-1950s the house was first taken over by their
        daughter Catherine, and then later by their son Nelson. Nelson Lagerin was a radio
        technician with the Norwalk Traffic and Parking Department. After Nelson died the
        house was rebuilt in 1994.
        """
    },
    # 8 Westview
    "5-73B-15-0": {
        "Notes": f"""
        When the original owners of this house held a housewarming party in October 1940,
        long before houses on Westview were reliably numbered, they referred to the house
        as "Fernwood".
        """
    },
    # 14 Westview
    "5-73A-13-0": {
        "YearBuilt": 1940,
        "valid_from": 1940,
        "Notes": f"""
        Among the residents here were <a href="https://www.rotonhill.com/mainframes">
        Cuthbert Hurd</a>, the Director of Applied Science at IBM, and Paleontologist
        <a href="https://en.wikipedia.org/wiki/Betty_Kellett_Nadeau">Betty Kellett Nadeau</a>.
        <p>The original house was replaced in 2017.
        """
    },
    # 15 Westview
    "5-73B-10-0": {
        "Notes": f"""
        This was the first home built by Godfrey Shaw on Westview Lane. Shaw would go on
        to build most of the other houses on the lane over the following decade. In about
        1975 the large original lot was subdivided into seven smaller parcels.<p>
        The Shaws apparently lived in the house initially, and then in 1931 sold the
        place to Helen and Howard Rankin Wilkes (1905-1996). Howard Wilkes was a stock
        broker, and led the effort to save the <a href="https://maps.app.goo.gl/3ktaWXxHrCt7AjqNA">
        old Brookside School on Flax Hill Road</a>. When that failed, he led the parent's
        association in advocating for the construction of the current school on Highland Ave.<p>
        In 1946 this house was purchased by Marcell and Jane Rand. Marcell was the
        son of James Rand, the Chairman of Remington-Rand (later Sperry-Rand), and was the
        Vice President of International Operations.
        """
    },
    # 16 Westview. It shows up as 1950, but I'm confident the Howes were living here at
    # least in 1946.
    "5-73A-18-0": {
        "YearBuilt": 1946,
        "valid_from": 1946,
        "Notes": f"""
        Paul Griswold Howes, the Director-Curator of the Bruce Museum in Greenwich,
        lived here from 1946 until his death in 1984.
        """
    },
    # 17 Westview. It was rebuilt, so we want to note the earlier house.
    "5-73B-46-0": {
        "YearBuilt": 1979,
        "Notes": f"""
        This house was apparently rebuilt in 2006.
        """
    },
    # 21 Westview
    "5-73A-35-0": {
        "Notes": f"""
        In the 1970s this was the home of John and Grace Devlin. John C. Devlin was an
        author and a reporter at The New York Times, focusing on nature and conservation.
        Grace was also an author and a consulting editor at Reader's Digest. She was
        known professionally as Grace Akin Naismith. Naismith was the name of her first
        husband; Grace's former <a href="https://en.wikipedia.org/wiki/James_Naismith">
        father-in-law invented basketball</a>.
        """
    },
    # 23 Westview
    "5-73A-10-0": {
        "Notes": f"""
        Godfrey and Alice Shaw lived here from about 1940 to 1968. Godfrey
        Shaw was a real estate developer, and he built most of the houses on Westview
        that went up in the 1930s and 1940s. The original house at 23 Westview burned
        down in 1987. The current house is largely new but retains many of the original
        features.
        """
    },
    # 310 Flax Hill Rd
    "5-77-4-0": {
        "Notes": f"""
        This house has a Norwalk Historical Society plaque that reads "Samuel W Semple
        House, c 1891".
        """
    },
    # 319 Flax Hill Rd
    "5-76B-5-0": {
        "YearBuilt": 1770,
        "valid_from": 1770,
        "Notes": f"""
        The historic home on this lot was demolished in 2017. See
        <a href="https://www.thehour.com/news/article/Historic-1770s-era-home-on-Flax-Hill-Road-torn-10934471.php">
        this article in the The Norwalk Hour</a> for the story, along with excellent photos of the
        original house.
        """
    },
    # 322 Flax Hill Rd
    "5-77-137-0": {
        "Notes": f"""
        This was the home of John Fodor (~1866-1932). Fodor was a Hungarian immigrant who
        came to this country in 1886, and owned this property by at least 1900. His wife and
        children lived here almost all of the 1900s. In the 1990s, their farm became a municipal
        open space.<p>
        """
    },
    # 328 Flax Hill Rd
    "5-77-138-0": {
        "Notes": f"""
        Although the parcel data says this house was built in 1903, the history of this
        house goes back to about 1810, when it was constructed by
        <a href="https://en.wikipedia.org/wiki/Eliphalet_Lockwood">Eliphalet Lockwood.</a><p>
        A city history says that Lockwood sold the place to Nehemiah Hanford, who also
        appears on a historical marker down the road at 347 Flax Hill Rd.<p>
        In the 1930s this was the address of the Norwalk Rug Cleaners, a venture of
        Joseph Fodor.<p>
        The building is now the home of the <a href="https://norwalkpreservation.org/">
        Norwalk Preservation Trust</a>, among other related organizations.
        """
    },
    # 330 Flax Hill Rd (roughly)
    "5-77-5-0": {
        "Location": "Fodor Farm",
        "Notes": f"""
        This area was for hundreds of years a working farm, with orchards and animals and
        small-scale horticulture. In that way, it was exactly like all the surrounding
        area. What sets this particular plot apart is that it was the <i>last</i> remaining
        section in this neighborhood that hadn't already been subdivided and developed.<p>
        So when the Fodor family sold the land in the 1990s with the intention of putting
        up 50+ homes, just like everyone else had been doing for decades, there was a
        grassroots effort to preserve the property as open space. Eventually the city
        acquired the land and created a durable open space for the community.
        """
    },
    # 341 Flax Hill Rd
    "5-73B-22-0": {
        "YearBuilt": 1780,
        "valid_from": 1780,
        "Notes": f"""
        This was the homestead of Sally Ann Keeler, who inherited much of the land
        around here when her father David Lockwood died in 1835. The original house
        was described as a 12-room, two story house, with an attic. Of course that
        means 12 rooms in total, not just bedrooms. That house burned to the ground
        in 1912, and was replaced that year by William G Shaw. There's much more
        detail about all this in <a href="https://www.rotonhill.com/the-keeler-property">
        The Keeler Property</a>.<p>
        It appears that when this house was sold in 1918, it was called "Restawhile",
        and sat on two acres.
        """
    },
    # 343 Flax Hill Rd
    "5-73B-21-0": {
        "Notes": f"""
        The home currently at 3 Rochelle originally faced Flax Hill. The lot that
        is now 343 Flax Hill was its front yard, with a large circular driveway. When
        the lot was split in 1979 the house was reversed to face Rochelle.<p>
        From about 1936 until his death in 1954, this was the home of
        <a href="https://en.wikipedia.org/wiki/C._E._Hooper">Claude E. Hooper</a>, who
        measured radio audience sizes, much like Nielsen later did for television. In
        the late 1940s radio people would ask each other "How's your Hooper?" to see
        how popular their shows were.
        """
    },
    # 347 Flax Hill Rd
    "5-73B-20-0": {
        "Notes": f"""
        <a href="https://www.rotonhill.com/neighbors/captain-ira-ford">Captain Ira Ford</a>
        lived here from the 1840s until his death in 1858. His wife was the former Phebe
        Bouton, whose sister Hannah lived nearby at 354 Highland Ave.<p>
        This house has a Norwalk Historical Society plaque that notes that
        <a href="https://www.rotonhill.com/neighbors/george-platt">George and Mary Platt</a>
        lived here in the 1860s.<p>
        Alexander and Maria Rummler lived here in the early 1900s. Alexander was an artist
        and sat on the Board of Education. Maria was the first woman elected to the Norwalk
        City Council.<p>
        There's a second historical plaque on this property, on another building behind
        the main house, that reads "Nehemiah Hanford House c1780".
        """
    },
    # 378 Flax Hill Rd
    "5-78-5-0": {
        "Notes": f"""
        In 1865 this was the home of Josiah Tristram (1827-1886), who played a role in the
        <a href="https://www.rotonhill.com/the-adams-express-robbery">Adams Express
        Train Robbery</a>. The first arrests took place here under the watchful eye
        of famous detective Alan Pinkerton.<p>
        Josiah's son William Henry Tristram (1865-1931) was the popular postman on the
        Rowayton rural route. He lived here until the early 1920s.
        """
    },
    # 384 Flax Hill Rd
    "5-78-4-0": {
        "Notes": f"""
        In the 1930s and 1940s, this was the home of Calvin Ira Crocker (1875-1951). Crocker
        was the Chief Engineer for the New York ferries. He was also the Chief Engineer for
        the construction of the Queenboro Bridge, and in 1927 was described as the Chief
        Engineer for the Brooklyn and Manhattan Bridges.<p>
        Crocker's wife was the former Mary Lavinia Broadhurst (1885-1968), and this was her
        house. She had inherited the house from her parents in the 1920s, and in fact she
        lived there for many years after Calvin died.
        """
    },
    # 387 Flax Hill Rd
    "5-73B-6-0": {
        "Notes": f"""
        21-year-old Augusta Getner moved into this house when she married John Zilske in 1909.
        John was a florist at the Traendly greenhouses. He died in 1949, but Augusta celebrated
        her 100th birthday at this same house in 1988.
        """
    },
    # 388 Flax Hill Rd
    "5-78-3-0": {
        "Notes": f"""
        This house has a Norwalk Historical Society plaque that reads "Lewis Raymond Sr House c. 1810".
        This house is wood framed, but Lewis Raymond Jr was a brickmason, so his nearby house at
        26 Keeler is made of brick.<p>
        In the 1910s this was the home of artist and architect Harry Stacey Benton (1877-1947) and
        his then-wife Elsie N. Benton (1878-1953). Elsie ran a Norwalk interior design firm called
        Yonder Studio. They later moved around the corner to 377 Highland, but they
        also owned much of the land behind these houses, land that is today Topping Lane. Their
        son Burt Benton lived at 5 Topping Lane.
        <p>
        In the 1930s this was the home of Douglas Pairman Hall, a well-known architect specializing
        in theaters, and his wife Aimee Green Hall.
        """
    },
    # Wetlands along Keeler Ave
    "5-73B-2-0": {
        "Notes": f"""
        This area was acquired by the Connecticut Light & Power Company in 1935 from the Hain
        Brothers: Otto, Fred and Louis. Louis Hain lived next door at 4 Keeler Ave.
        """
    },
    # 398 Flax Hill Rd
    "5-78-2-0": {
        "Notes": f"""
        Alexander Getner (1873-1954) was a florist at the Traendly greenhouses. He and his wife
        Magdelena lived here or hereabouts from the early 1900s until Magdelena died in 1962.
        A map from 1923 shows that "Aleck & Megy" Getner owned much of the adjoining land that
        is now Primrose Court and Iris Court.<p>
        Alexander's sister Augusta was married to John Zilske. The Zilskes lived across Flax Hill,
        and John was also a gardener at Traendly's.
        """
    },
    # 459 Flax Hill Rd
    "5-72-3-0": {
        "Notes": f"""
        This was the old location of Brookside School, one of the oldest schools in Norwalk.
        It is unclear when it opened, but in 1901 Samuel Richards Reed spoke about attending
        the school back in 1847, so it was open by then, at least. The school was shut down in
        1939, and its replacement opened on Highland Ave. in 1954.<p>
        This property was later purchased by Harry J. Getner, the president of the
        Connecticut Ice Machine Company, who had attended the school as a child. In the
        1960s he remodeled the building, keeping its character but giving it a new life as a
        residence.
        """
    },
    # 521 Flax Hill Rd
    "5-71-6A-0": {
        "Notes": f"""
        This house has a Norwalk Historical Society plaque that reads "Samuel Richards IV
        House c. 1815".
        """
    },
    # 537 Flax Hill Rd
    "5-71-8-0": {
        "Notes": f"""
        This house has a Norwalk Historical Society plaque that reads "Reed House c. 1790".
        The parcel data says that the place was built in 1900, so I'm not sure how to
        reconcile that.
        """
    },
    # 51 Rampart Rd
    "5-73A-14-0": {
        "Notes": f"""
        This was originally built as the Photography Studio of Alice B. Shaw. Shaw had
        previously been the manager of Manugian's in South Norwalk, and had a long portrait
        photography career. Alice Shaw's husband was real estate developer Godfrey Shaw. The
        two of them lived at 23 Westview Lane, and there was a convenient path through the
        woods for Alice to get to her studio. 
        """
    },
    # 6 Oak Hill Rd
    "5-73B-42-0": {
        "valid_from": 1968,
    },
    # 40 Highland Ave
    "6-16C-1-0": {
        "Location": "The Rockledge Mansion at 40 Highland Ave",
        "Notes": f"""
        James Augustine Farrell, the President of U.S. Steel, first built a mansion on this
        property in 1913. That mansion immediately burned down, so in 1916 he built a second
        one, and that one's still standing (see the whole story at
        <a href="https://www.historicrowayton.org/the-farrell-estate-rock-ledge">Historic
        Rowayton</a>).<p>
        After the Farrells died in the early 1940s, Darien resident James Rand, the
        Chairman of Remington-Rand, bought the mansion as a headquarters for his company.
        The first practical commercial computer, the UNIVAC I, was developed in the barns
        across Highland Ave, now the Rowayton Library. Post-war Remington-Rand executives
        Douglas MacArthur and Leslie R. Groves worked out of this location.
        """,
        "valid_from": 1913,
        "YearBuilt": 1913,
    },
    # 188 Highland Ave
    "5-82-88-0": {
        "Notes": f"""
        This house has a historical plaque that reads "The Thomas Farmhouse c. 1880".
        """
    },
    # 239 Highland Ave, approximately.
    # Rowayton Woods. This is the survivor of de-duplication, so we want it to represent
    # the whole development.
    "5-80-200-1/01": {
        "Location": "Rowayton Woods Dr",
    },
    # 284 Highland Ave
    "5-81-157-0": {
        "Notes": f"""
        This home has a historical plaque identifying it as the "William H Lockwood House
        c. 1870". In 1878, Lockwood was living here with his parents-in-law Dilazon and
        Hannah Allen. They were the first people alerted when their neighbor
        <a href="https://www.rotonhill.com/the-case-of-the-miserly-millionaire">Johan
        Heinrich Schulte was brutally murdered.</a>.
        """
    },
    # 287 Highland Ave
    "5-80-28-0": {
        "Notes": f"""
        This house has a Norwalk Historical Society plaque that's a little hard to read,
        but I think it says "Nathan Brown House", and has the dates 1790 and 1840.
        """
    },
    # 297 Highland Ave
    "5-80-30-0": {
        "Notes": f"""
        This house has a Norwalk Historical Society plaque that reads "Ira Ford Hoyt House,
        c. 1859". It was built by Ira Ford Hoyt (1824-1887), who was a lumber dealer and builder.
        His mother Hannah Smith Hoyt <a href="index.html?parcel=5-81-1-0">lived up the street</a>,
        as did his namesake <a href="index.html?parcel=5-73B-20-0">Captain Ira Ford</a>.<p>
        Ira's son Dudley Ely Hoyt (1866-1921) eventually took over the house. He was also a builder,
        who among other things built the original Norwalk Yacht Club building. In 1907 Dudley and
        some colleagues proposed building a trolley line between South Norwalk and Darien, over
        Roton Hill. Dudley must have named after Dudley Pettibone Ely, the first mayor of South
        Norwalk.<p>
        Dudley had a daughter named Margaret Hoyt Smith (1905-2001), who was the first female
        architect in Norwalk. She designed the Norwalk Historical Society Museum, among other
        things. Margaret took over the family home and lived there until 1959, when she sold the
        land to the city so it could build Brien McMahon High School. The 100-year-old house was
        moved across the street to its present location.<p>
        Another son of Ira Ford Hoyt was Ira Mortimer Hoyt (1854-1923), the proprietor of
        <a href="https://historicbuildingsct.com/hoyts-theatre-1892/">Hoyt's Theater in South
        Norwalk</a>, plus many other theaters. Mortimer's son Clegg Hoyt was an actor who
        among many other roles had a small part in the Star Trek pilot
        (<a href="https://www.imdb.com/name/nm0398455/?ref_=ext_shr_lnk">IMDb</a>).
        """
    },
    # 300 Highland Ave
    "5-81-100-0": {
        "Notes": f"""
        Brien McMahon High School was built on Ira Ford Hoyt's former property (among others),
        which by that point was occupied by his granddaughter, architect Margaret Hoyt Smith.
        They moved the Hoyt home across the street to its present location at 297 Highland.
        Margaret ensured that the construction spared a set of large juniper trees that had
        been planted by her grandfather.
        <p>
        The school was named for <a href="https://en.wikipedia.org/wiki/Brien_McMahon">Brien
        McMahon (1903-1952)</a>, a United States senator and an enthusiastic advocate for
        Nuclear weaponry.
        <p>
        The high school was also the original location of Norwalk Community College, which
        held classes in the afternoon when High School classes were not in session. The
        college moved to the former Remington Rand factory at 333 Wilson Ave. in about 1971,
        before finally moving to its present location in 1991.
        """
    },
    # 318 Highland Ave
    "5-81-94-0": {
        "Notes": f"""
        In the 1920s, before there were reliable house numbers on this stretch of Highland,
        the owners of this home referred to it as "Locust Knoll".
        """
    },
    # 354 Highland Ave
    "5-81-1-0": {
        "Notes": f"""
        This was the home Aaron Gregory Hoyt and his wife Hannah Smith Bouton. Aaron died in
        1836, and Hannah lived here until her death in 1873. Their son Ira Ford Hoyt, who
        would eventually live down the street at 297 Highland Ave, was named after their
        brother-in-law Captain Ira Ford. Hannah's sister Phebe went to Troy to marry the
        steamboat Captain, but when he retired they moved back to Norwalk in 347 Flax Hill
        Rd, just up the street.<p>
        Aaron and Hannah are buried in the tiny Hoyt-Bouton Cemetery on Witch Lane.
        """,
    },
    # 11 Keeler Ave
    "5-72-19-0": {
        "Notes": f"""
        This house has a Norwalk Historical Society plaque that reads "George & Mary Smith
        House – c. 1840". Mary Esther Hoyt Smith (1807-1898) was the daughter of Polly
        Waring Hoyt (1779-1882) who lived up the road.<p>
        Note that the parcel data says this house was built in 1891, not 1840. Was it
        perhaps rebuilt?
        """,
    },
    # 26 Keeler Ave
    "5-73B-1A-0": {
        "Notes": f"""
        A Norwalk Historical Society plaque on this house says "Lewis Raymond Jr. House 1829".
        Lewis Raymond Jr. was a brickmason, and this is accordingly a brick house. In fact,
        it is generally regarded as the first brick house built in Norwalk. Lewis Raymond Sr
        lived nearby at 388 Flax Hill Rd, according to the plaque on that house.
        """
    },
    # 2 Richards Ave
    "5-72-27-0": {
        "Notes": f"""
        This house has a Norwalk Historical Society plaque that reads "Captain Eli Reed
        House c. 1780".<p>
        According to the 1851, 1858 and 1867 maps, this was the house of J. Lockwood,
        who I think was Jacob Lockwood, the brother of Sally Ann Keeler. But there's
        also a marker on 28 Richards Ave that says it's the Jacob Lockwood Homestead
        in 1842. Perhaps he moved?
        """
    },
    # 23 Richards Ave
    "5-71-14-0": {
        "YearBuilt": 1957,
        "valid_from": 1957,
        "Notes": f"""
        This is <a href="https://www.reynoldsfarms.net/">Reynolds Farms Nursery</a>. Reynolds
        Farms was originally on Scribner, and was consumed by the construction of I-95. The
        business was taken over by an employee and moved to the present location.
        """,
    },
    # 26 Richards Ave
    "5-72-48-0": {
        "Notes": f"""
        This house has a plaque that reads "Keeler Avenue Homestead, 1804". Note that it's not
        a Norwalk Historical Society plaque.
        """
    },
    # 28 Richards Ave
    "5-72-25-0": {
        "Notes": f"""
        There is a plaque on this house that reads "Jacob Lockwood Homestead 1842". Jacob
        Lockwood (1794-1863) was the son of David Lockwood (1767-1835). When his father
        died he inherited considerable property in this area, as did his sister Sally Ann
        Keeler (1804-1874).<p>
        Maps from 1851 to 1867 appear to show a J. Lockwood living 2 Richards Ave, so he
        may have moved down the road a bit.
        """
    },
    # 286 Rowayton Ave
    "6-31-16-0": {
        "Notes": f"""
        There is a historical plaque on this house that reads "The George W. Bryan House c. 1887".
        """
    },
    # 290 Rowayton Ave
    "6-31-17-0": {
        "Notes": f"""
        There is a historical plaque on this house that reads "The Ephraim Thomes House c. 1887".
        """
    },
    # 299 Rowayton Ave
    "6-26-20-0": {
        "Notes": f"""
        There is a historical plaque on this house that reads "The Traendly &
        Schenck House Built c1900 Moved c1932".
        """
    },
    # 337 Rowayton Ave
    "6-27-24-0": { 
        "Notes": f"""
        There is a historical plaque on this house that reads "The Cyrus & Polly Fitch House c. 1812".
        """
    },
    # 362 Rowayton Ave
    "6-28-2-0": {
        "Notes": f"""
        There is a historical plaque on this house that reads "Noyes Mather House c. 1790".
        """
    },
    # 374 Rowayton Ave
    "6-28C-22-0": {
        "Notes": f"""
        This house has a historical plaque that reads "The Julius and Bessie L. West House c. 1924".
        """
    },
    # 381 Rowayton Ave.
    "5-79-1-0": {
        "Location": "Union Cemetery",
        "StreetName": "ROWAYTON AVE",
        "StreetNum": 381,
        "valid_from": 1849,
        "YearBuilt": 1849,
        "Notes": f"""
        Rowayton Union Cemetery was established in 1849.
        """,
    },
    # 409 Rowayton Ave.
    "5-79-3-0": {
        "Location": "Brookside Cemetery",
        "StreetName": "ROWAYTON AVE",
        "StreetNum": 409,
        "Notes": f"""
        This cemetery operated between approximatey 1724 and 1867, when it was replaced
        by the Rowayton Union Cemetery down the road.
        """,
        "valid_from": 1724,
        "YearBuilt": 1724,
    },
    # 11 Sheffield Ave
    "6-28C-6-0": {
        "Notes": f"""
        This was the home of William P. and Sarah Tristram. William was the Sexton and
        Groundskeeper for the newly-opened Rowayton Union Cemetery. William's father lived
        across the Five Mile River in Darien, and his brother Josiah lived at 378 Flax Hill
        Rd. <a href="https://www.historicrowayton.org/11-sheffield-avenue">Historic Rowayton
        has more of the story of William & Sarah</a>.
        """
    },
    # 6 Charcoal Rd
    "5-81-253-0": {
        "Notes": f"""
        There's a chance that this was the home of Major George Hoyt in the 1860s, and if
        so then it's the house that Johan Heinrich Schulte purchased shortly before he was
        <a href="https://www.rotonhill.com/the-case-of-the-miserly-millionaire">murdered
        in the nearby woods in 1878.</a>
        """
    },
    # 2 Hadik Parkway
    "5-77-56-A/1": {
        "Location": "2 Hadik Parkway, and Hadik Hall",
        "Notes": f"""
        From the 1950s to the 1980s, there was a community center here called Hadik
        Hall. Hadik Hall hosted wedding receptions, dances, socials, club and political
        meetings, dinners, and in 1952 the annual Fairfield County Rabbit Breeders Show.
        Neighbors routinely complained of traffic and trash left behind after these
        events.<p>
        In the early 1980s the hall was replaced by the current townhouses.
        """,
        "YearBuilt": 1950,
        "valid_from": 1950,
    },
    # 45 Soundview Ave
    "5-77-135-0": {
        "YearBuilt": 1927,
        "valid_from": 1927,
        "Notes": f"""
        From the late 1920s to at least 1976, this was the location of Kery's Radio (and
        later TV) Repair. Frank Kery was already known as Norwalk's "Radio Doctor" by 1927.
        At the same location was Kery's Service Station, repairing cars and selling gas.
        The Kery family lived nearby at 9 Pogany St.
        """
    },
    # 57 Soundview Ave
    "5-77-54-0": {
        "Notes": f"""
        This was the home of Joseph Hadik, namesake of Hadik Parkway, and proprietor of
        <a href="index.html?parcel=5-77-56-A/1&year=1950">Hadik Hall</a> and the earlier
        <a href="index.html?parcel=HadikField&year=1922">Hadik Field</a>.
        """
    },
    # 23 Vanderbilt Ave.
    "5-80-23-0": {
        "Notes": f"""
        This house has a historical plaque that reads "Harold and May Wilson House, c. 1925".
        """
    },
}

def main():
    try:
        data = json.load(sys.stdin)
    except Exception as e:
        sys.stderr.write(f"Error parsing JSON from stdin: {e}\n")
        sys.exit(1)

    features = data.get("features", [])
    # Explicitly add some features
    features.extend(ADDED_FEATURES)

    patched_count = 0

    for feat in features:
        props = feat.setdefault("properties", {})
        
        # Check standard casing variants if ID_FIELD doesn't match directly
        parcel_id = str(
            props.get(ID_FIELD) or 
            props.get("PARCEL_ID") or 
            props.get("parcel_id") or 
            props.get("MAP_BLOCK_LOT") or 
            ""
        ).strip()

        if parcel_id in EDITS:
            overrides = EDITS[parcel_id]
            props.update(overrides)

            patched_count += 1

    sys.stderr.write(f"Added {len(ADDED_FEATURES)} features\n")
    sys.stderr.write(f"Patched {patched_count} features out of {len(features)} total.\n")

    # Stream out 1 feature per line
    sys.stdout.write('{\n"type": "FeatureCollection",\n"features": [\n')
    for i, feature in enumerate(features):
        line = json.dumps(feature, separators=(',', ':'))
        if i < len(features) - 1:
            sys.stdout.write(f"  {line},\n")
        else:
            sys.stdout.write(f"  {line}\n")
    sys.stdout.write(']\n}\n')

if __name__ == "__main__":
    main()

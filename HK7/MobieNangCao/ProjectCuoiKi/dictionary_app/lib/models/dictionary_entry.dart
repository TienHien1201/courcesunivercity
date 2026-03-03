// lib/models/dictionary_entry.dart
class DictionaryEntry {
  final String? id;
  final String word;
  final String? phonetic;
  final List<Meaning> meanings;
  final List<Phonetic> phonetics;
  // Fields used by SQLite database
  final String? meaning;
  final String? example;
  final String? audioUrl;

  DictionaryEntry({
    this.id,
    required this.word,
    this.phonetic,
    this.meanings = const [],
    this.phonetics = const [],
    this.meaning,
    this.example,
    this.audioUrl,
  });

  factory DictionaryEntry.fromJson(Map<String, dynamic> json) {
    List<Meaning> meanings = [];
    if (json['meanings'] != null) {
      meanings =
          (json['meanings'] as List)
              .map((meaning) => Meaning.fromJson(meaning))
              .toList();
    }

    List<Phonetic> phonetics = [];
    if (json['phonetics'] != null) {
      phonetics =
          (json['phonetics'] as List)
              .map((phonetic) => Phonetic.fromJson(phonetic))
              .toList();
    }

    String? firstMeaning;
    String? firstExample;
    if (meanings.isNotEmpty && meanings[0].definitions.isNotEmpty) {
      firstMeaning = meanings[0].definitions[0].definition;
      firstExample = meanings[0].definitions[0].example;
    }

    String? firstAudioUrl;
    for (var phonetic in phonetics) {
      if (phonetic.audio != null && phonetic.audio!.isNotEmpty) {
        firstAudioUrl = phonetic.audio;
        break;
      }
    }

    return DictionaryEntry(
      word: json['word'] ?? '',
      phonetic: json['phonetic'],
      meanings: meanings,
      phonetics: phonetics,
      meaning: firstMeaning ?? json['meaning'],
      example: firstExample ?? json['example'],
      audioUrl: firstAudioUrl ?? json['audio_url'],
    );
  }

  factory DictionaryEntry.fromMap(Map<String, dynamic> map) {
    return DictionaryEntry(
      id: map['id'],
      word: map['word'] ?? '',
      phonetic: map['phonetic'],
      meaning: map['meaning'],
      example: map['example'],
      audioUrl: map['audio_url'],
      // These will be empty for database entries
      meanings: [],
      phonetics: [],
    );
  }

  Map<String, dynamic> toMap() {
    return {
      'id': id,
      'word': word,
      'phonetic': phonetic,
      'meaning': meaning,
      'example': example,
      'audio_url': audioUrl,
    };
  }
}

class Phonetic {
  final String? text;
  final String? audio;
  final String? sourceUrl;

  Phonetic({this.text, this.audio, this.sourceUrl});

  factory Phonetic.fromJson(Map<String, dynamic> json) {
    return Phonetic(
      text: json['text'],
      audio: json['audio'],
      sourceUrl: json['sourceUrl'],
    );
  }

  Map<String, dynamic> toJson() => {
    'text': text,
    'audio': audio,
    'sourceUrl': sourceUrl,
  };
}

class Meaning {
  final String partOfSpeech;
  final List<Definition> definitions;

  Meaning({required this.partOfSpeech, required this.definitions});

  factory Meaning.fromJson(Map<String, dynamic> json) {
    return Meaning(
      partOfSpeech: json['partOfSpeech'],
      definitions:
          (json['definitions'] as List)
              .map((d) => Definition.fromJson(d))
              .toList(),
    );
  }

  Map<String, dynamic> toJson() => {
    'partOfSpeech': partOfSpeech,
    'definitions': definitions.map((d) => d.toJson()).toList(),
  };
}

class Definition {
  final String definition;
  final List<String> synonyms;
  final List<String> antonyms;
  final String? example;

  Definition({
    required this.definition,
    required this.synonyms,
    required this.antonyms,
    this.example,
  });

  factory Definition.fromJson(Map<String, dynamic> json) {
    return Definition(
      definition: json['definition'],
      synonyms:
          json['synonyms'] != null ? List<String>.from(json['synonyms']) : [],
      antonyms:
          json['antonyms'] != null ? List<String>.from(json['antonyms']) : [],
      example: json['example'],
    );
  }

  Map<String, dynamic> toJson() => {
    'definition': definition,
    'synonyms': synonyms,
    'antonyms': antonyms,
    'example': example,
  };
}

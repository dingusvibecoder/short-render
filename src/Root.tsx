import React from 'react';
import {Composition} from 'remotion';
import {Card} from './card/Full';
export const Root: React.FC = () => <Composition id="Card" component={Card} width={1080} height={1920} fps={30} durationInFrames={1013} />;
